# SPDX-License-Identifier: GPL-2.0-or-later
"""sotc: launcher self-update from the port's GitHub releases.

The launcher asks GitHub for the latest release (SOTC_UPDATE_URL replaces the API address, for
tests: a file:// or http:// URL of the same JSON). When its tag is newer than the running
version and the user agrees, the release asset for the active package format is downloaded to the
update staging directory, checked (size, the SHA-256 digest GitHub reports for the asset, archive
or AppImage integrity, layout) and installed with backup and automatic rollback:

- Windows frozen bundle: downloads SotC-PC.zip, unpacks to <port>/update/new/SotC-PC/, starts a
  copied applier with --apply-update once the launcher closes.
- Linux AppImage ($APPIMAGE): downloads SotC-PC-linux-x86_64.AppImage next to the AppImage, keeps
  <name>.old as backup, atomically replaces the AppImage and relaunches it.
- Linux portable bundle (.tar.gz): downloads SotC-PC-linux-x86_64.tar.gz, unpacks to update/new/,
  atomically replaces files and symlinks while keeping user/, update/ and sotc.ini, then
  relaunches AppRun.
"""
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import ssl
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
import zipfile

REPOSITORY = 'AjncSystem/ShadowOfTheColossus-PC'
_REPO_PATTERN = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_][A-Za-z0-9_.-]*')


class UpdateCancelled(Exception):
    """Raised when the user cancels a release download before installation begins."""


def package_repository(folder=None):
    """The repository a packaged copy updates from.

    A fork's package carries launcher/update_repo.txt ("owner/name", written by package_sotc.sh /
    build_appimage.sh from SOTC_UPDATE_REPO), so its players get the fork's releases. The file is
    never in git: the source always names this repository, and merging a fork cannot change it.
    """
    if folder is None:
        frozen = getattr(sys, 'frozen', False)
        lookup_dir = Path(sys.executable).resolve().parent / 'launcher' if frozen else Path(__file__).resolve().parent
    else:
        lookup_dir = Path(folder)
    try:
        text = (lookup_dir / 'update_repo.txt').read_text(encoding='utf-8').strip()
        if _REPO_PATTERN.fullmatch(text):
            return text
    except (OSError, ValueError):
        pass
    if folder is None:
        env_repo = os.environ.get('SOTC_UPDATE_REPO', '').strip()
        if _REPO_PATTERN.fullmatch(env_repo):
            return env_repo
    return REPOSITORY


def release_urls(repository):
    return (f'https://api.github.com/repos/{repository}/releases/latest',
            f'https://github.com/{repository}/releases')


RELEASES_URL, RELEASES_PAGE = release_urls(package_repository())
ASSET_NAME = 'SotC-PC.zip'
# sotc: the Linux assets of a release (packaging/linux, .github/workflows/linux-appimage.yml).
APPIMAGE_ASSET = 'SotC-PC-linux-x86_64.AppImage'
TARBALL_ASSET = 'SotC-PC-linux-x86_64.tar.gz'
TOP = 'SotC-PC'


def running_appimage():
    """The AppImage file this launcher runs from (AppRun's $APPIMAGE), or None (Windows, portable
    tarball, or a source checkout). An AppImage is updated by replacing that one file."""
    path = os.environ.get('APPIMAGE') if sys.platform.startswith('linux') else None
    return Path(path) if path and Path(path).is_file() else None


def running_portable_linux(port_dir=None):
    """The root folder of a Linux portable .tar.gz bundle (<root>/AppRun +
    <root>/usr/share/sotc-pc/bin/bb-probe), or None on AppImage/Windows/source checkout."""
    if not sys.platform.startswith('linux') or running_appimage() or getattr(sys, 'frozen', False):
        return None
    base = Path(port_dir).resolve() if port_dir else Path(__file__).resolve().parent.parent
    if base.parts[-3:] != ('usr', 'share', 'sotc-pc'):
        return None
    bundle = base.parent.parent.parent
    if (bundle / '.git').exists() or (base / '.git').exists():
        return None
    if (bundle / 'AppRun').is_file() and (base / 'bin' / 'bb-probe').is_file():
        return bundle
    return None


def install_kind(port_dir=None):
    """'appimage', 'tarball', 'zip', or None for an uninstalled source checkout."""
    if running_appimage():
        return 'appimage'
    if running_portable_linux(port_dir):
        return 'tarball'
    if getattr(sys, 'frozen', False):
        return 'zip'
    return None


def can_update(port_dir=None):
    """True where the launcher can install an update directly: frozen Windows, AppImage, or
    portable Linux bundle."""
    return install_kind(port_dir) is not None


KEEP = ('user', 'update')  # top-level names an update never writes into
USER_AGENT = 'SotC-PC-launcher'


def version_key(text):
    """'0.57-opt5' -> (0, 57, 5); '0.79.0' -> (0, 79); '0.58' -> (0, 58)."""
    nums = [int(n) for n in re.findall(r'\d+', text or '')]
    while len(nums) > 2 and nums[-1] == 0:
        nums.pop()
    return tuple(nums)


_context = None


def _ssl_context():
    """Verifying context with every root available: the system's (on Windows the ROOT and CA
    stores, loaded by create_default_context), certifi's bundle when installed (issue #359), and
    standard Linux CA bundle paths plus the AppImage's bundled fallback (an Ubuntu-built AppImage
    hardcodes /usr/lib/ssl which does not exist on Arch/Fedora/SteamOS). Verification is never disabled."""
    global _context
    if _context is None:
        context = ssl.create_default_context()
        try:
            import certifi
            context.load_verify_locations(cafile=certifi.where())
        except (ImportError, OSError, ssl.SSLError):
            pass
        if sys.platform.startswith('linux'):
            bundled = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                   'ssl', 'ca-certificates.crt')
            for ca_path in ('/etc/ssl/certs/ca-certificates.crt',
                            '/etc/pki/tls/certs/ca-bundle.crt',
                            '/etc/ssl/ca-bundle.pem',
                            '/etc/ssl/cert.pem',
                            bundled):
                if os.path.isfile(ca_path):
                    try:
                        context.load_verify_locations(cafile=ca_path)
                    except (OSError, ssl.SSLError):
                        pass
        _context = context
    return _context


def is_cert_error(error):
    """True when the error (or the URLError wrapping it) is a failed certificate check."""
    return isinstance(error, ssl.SSLCertVerificationError) or \
        isinstance(getattr(error, 'reason', None), ssl.SSLCertVerificationError)


def _open(url, timeout):
    request = urllib.request.Request(url, headers={'Accept': 'application/vnd.github+json',
                                                   'User-Agent': USER_AGENT})
    context = _ssl_context() if url.lower().startswith('https:') else None
    return urllib.request.urlopen(request, timeout=timeout, context=context)


def latest_release(timeout=10, port_dir=None):
    """The latest release with this system's asset (AppImage / portable tarball / Windows zip),
    as a dict, or None."""
    with _open(os.environ.get('SOTC_UPDATE_URL') or RELEASES_URL, timeout) as response:
        data = json.load(response)
    if not data.get('tag_name'):
        return None
    kind = install_kind(port_dir)
    if kind == 'appimage':
        candidates = ((APPIMAGE_ASSET, 'appimage'),)
    elif kind == 'tarball':
        candidates = ((TARBALL_ASSET, 'tarball'),)
    elif kind == 'zip' or not sys.platform.startswith('linux'):
        candidates = ((ASSET_NAME, 'zip'),)
    else:
        candidates = ((APPIMAGE_ASSET, 'appimage'), (TARBALL_ASSET, 'tarball'), (ASSET_NAME, 'zip'))
    assets = data.get('assets', [])
    asset, chosen_kind = None, None
    for name, candidate_kind in candidates:
        asset = next((a for a in assets if a.get('name') == name), None)
        if asset:
            chosen_kind = candidate_kind
            break
    if not asset:
        return None
    digest = asset.get('digest') or ''
    return {'version': data['tag_name'].lstrip('vV'), 'name': data.get('name') or data['tag_name'],
            'notes': data.get('body') or '', 'page': data.get('html_url') or '',
            'url': asset['browser_download_url'], 'size': int(asset.get('size') or 0),
            'sha256': digest[7:].lower() if digest.startswith('sha256:') else '',
            'asset_name': asset['name'], 'kind': chosen_kind,
            'appimage': chosen_kind == 'appimage'}


_ENGLISH = re.compile(r'^##[ \t]+(?:in[ \t]+)?english(?:[ \t]+version)?[ \t:]*$', re.I | re.M)
_OTHER_LANGUAGE = re.compile(r'^##[ \t]+(?:portugu[eê]s[a-z]*|em[ \t]+portugu[eê]s|vers[aã]o[ \t]+em[ \t]+portugu[eê]s)'
                             r'[ \t:]*$', re.I | re.M)


def notes_for(notes, english):
    """The part of a release body in the launcher's language: a '## English' section holds the
    English notes; the text before it is the Portuguese one. Without that section, the whole body."""
    notes = notes or ''
    heading = _ENGLISH.search(notes)
    if not heading:
        return notes.strip()
    if not english:
        return notes[:heading.start()].strip() or notes.strip()
    rest = notes[heading.end():]
    other = _OTHER_LANGUAGE.search(rest)
    return (rest[:other.start()] if other else rest).strip() or notes.strip()


def is_newer(release, current):
    return bool(release) and version_key(release['version']) > version_key(current)


def update_dir_for(port_dir):
    """Where downloads go: next to the AppImage (.sotc-update), or <bundle>/update for Linux
    tarball / Windows frozen builds (same filesystem so replacement is atomic)."""
    appimage = running_appimage()
    if appimage:
        return appimage.parent / '.sotc-update'
    portable = running_portable_linux(port_dir)
    if portable:
        return portable / 'update'
    return Path(port_dir) / 'update'


def is_writable_target(port_dir=None):
    """Returns (ok, target_path) checking write permission on the installation target."""
    appimage = running_appimage()
    if appimage:
        folder = appimage.parent
        target = appimage
    else:
        portable = running_portable_linux(port_dir)
        folder = portable if portable else Path(port_dir)
        target = folder
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / f'.sotc-write-test-{os.getpid()}'
        probe.write_text('', encoding='utf-8')
        probe.unlink()
        if appimage and not os.access(appimage, os.W_OK):
            return False, target
        return True, target
    except OSError:
        return False, target


def _stream_download(url, part, expected_size, expected_sha256, progress=None, cancel_event=None, stage=None):
    """Streams `url` to `part` in 256 KiB chunks, supporting cancellation and SHA-256 verification."""
    digest, done = hashlib.sha256(), 0
    try:
        with _open(url, 60) as response, open(part, 'wb') as out:
            total = int(response.headers.get('Content-Length') or expected_size or 0)
            while True:
                if cancel_event is not None and cancel_event.is_set():
                    raise UpdateCancelled('cancelled')
                chunk = response.read(256 * 1024)
                if not chunk:
                    break
                out.write(chunk)
                digest.update(chunk)
                done += len(chunk)
                if progress:
                    progress(done, total)
        if cancel_event is not None and cancel_event.is_set():
            raise UpdateCancelled('cancelled')
        if stage:
            stage('verify')
        if expected_size and done != expected_size:
            raise ValueError(f'download incomplete: {done} of {expected_size} bytes')
        if expected_sha256 and digest.hexdigest() != expected_sha256:
            raise ValueError('download damaged: SHA-256 does not match the release')
    except Exception:
        try:
            part.unlink()
        except OSError:
            pass
        raise


def download(release, update_dir, progress=None, cancel_event=None, stage=None):
    """Downloads and checks the release package:
    - AppImage: checks ELF/AppImage header and returns the staged AppImage path.
    - Linux tarball: unpacks and checks layout; returns the new SotC-PC folder.
    - Windows zip: unpacks and checks layout; returns the new SotC-PC folder."""
    update_dir = Path(update_dir)
    update_dir.mkdir(parents=True, exist_ok=True)
    kind = release.get('kind') or ('appimage' if release.get('appimage') else 'zip')
    if kind == 'appimage':
        return _download_appimage(release, update_dir, progress, cancel_event, stage)
    if kind == 'tarball':
        return _download_tarball(release, update_dir, progress, cancel_event, stage)
    return _download_zip(release, update_dir, progress, cancel_event, stage)


def _download_zip(release, update_dir, progress=None, cancel_event=None, stage=None):
    part = update_dir / (ASSET_NAME + '.part')
    _stream_download(release['url'], part, release.get('size') or 0, release.get('sha256') or '',
                     progress=progress, cancel_event=cancel_event, stage=stage)
    if stage:
        stage('extract')
    new = update_dir / 'new'
    shutil.rmtree(new, ignore_errors=True)
    with zipfile.ZipFile(part) as archive:
        names = archive.namelist()
        if f'{TOP}/SotC.exe' not in names:
            raise ValueError(f'not a SotC-PC release (no {TOP}/SotC.exe)')
        for name in names:
            parts = Path(name).parts
            if name.startswith(('/', '\\')) or ':' in name or '..' in parts or parts[0] != TOP:
                raise ValueError(f'unexpected path in the release: {name}')
        if archive.testzip() is not None:
            raise ValueError('the release zip is damaged')
        archive.extractall(new)
    part.unlink()
    return new / TOP


def _download_tarball(release, update_dir, progress=None, cancel_event=None, stage=None):
    part = update_dir / (TARBALL_ASSET + '.part')
    _stream_download(release['url'], part, release.get('size') or 0, release.get('sha256') or '',
                     progress=progress, cancel_event=cancel_event, stage=stage)
    if stage:
        stage('extract')
    new = update_dir / 'new'
    shutil.rmtree(new, ignore_errors=True)
    top_root = (new / TOP).resolve()
    try:
        with tarfile.open(part, 'r:gz') as archive:
            members = archive.getmembers()
            names = set()
            for member in members:
                raw_name = member.name.lstrip('./') if member.name.startswith('./') else member.name
                parts = Path(member.name).parts
                if (member.name.startswith(('/', '\\')) or not parts or '..' in parts or parts[0] != TOP
                        or member.isdev() or member.isfifo()):
                    raise ValueError(f'unexpected path in the release: {member.name}')
                if member.issym() or member.islnk():
                    link = Path(member.linkname)
                    if link.is_absolute():
                        raise ValueError(f'unexpected path in the release: {member.name} -> {member.linkname}')
                    if member.issym():
                        resolved = (new / Path(member.name).parent / link).resolve()
                    else:
                        resolved = (new / link).resolve()
                    try:
                        resolved.relative_to(top_root)
                    except ValueError as err:
                        raise ValueError(f'unexpected path in the release: {member.name} -> {member.linkname}') from err
                names.add(raw_name)
            if f'{TOP}/AppRun' not in names or f'{TOP}/usr/share/sotc-pc/bin/bb-probe' not in names:
                raise ValueError(f'not a SotC-PC Linux release (missing {TOP}/AppRun or bb-probe)')
            if hasattr(tarfile, 'tar_filter'):
                archive.extractall(new, members=members, filter='tar')
            else:
                archive.extractall(new, members=members)
    finally:
        try:
            part.unlink()
        except OSError:
            pass
    return new / TOP


def _download_appimage(release, update_dir, progress=None, cancel_event=None, stage=None):
    part = update_dir / (APPIMAGE_ASSET + '.part')
    _stream_download(release['url'], part, release.get('size') or 0, release.get('sha256') or '',
                     progress=progress, cancel_event=cancel_event, stage=stage)
    with open(part, 'rb') as check:
        head = check.read(16)
    # An ELF executable with the AppImage type-2 magic ("AI" 0x02 at offset 8).
    if head[:4] != b'\x7fELF' or head[8:11] != b'AI\x02':
        try:
            part.unlink()
        except OSError:
            pass
        raise ValueError('not an AppImage')
    os.chmod(part, 0o755)
    return part


def _clean_linux_env(strip_appimage=False):
    prefixes = ('TCL_LIBRARY', 'TK_LIBRARY', 'PYTHONHOME', 'PYTHONPATH', 'LD_LIBRARY_PATH')
    if strip_appimage:
        prefixes = ('APPDIR', 'APPIMAGE', 'ARGV0', 'OWD') + prefixes
    return {k: v for k, v in os.environ.items() if not k.startswith(prefixes)}


def apply_appimage(new_file, restart=True):
    """Replaces the running AppImage with the downloaded one and starts it; the caller then closes.
    The old file is kept as <name>.old (a running AppImage keeps working after its file is replaced:
    its contents stay mounted until it exits)."""
    target = running_appimage()
    if not target:
        raise ValueError('not running from an AppImage')
    backup = target.with_name(target.name + '.old')
    try:
        backup.unlink()
    except FileNotFoundError:
        pass
    try:
        os.link(target, backup)  # the old file's data, without copying it
    except OSError:
        shutil.copy2(target, backup)
    os.replace(new_file, target)
    if restart:
        try:
            subprocess.Popen([str(target)], cwd=str(target.parent), env=_clean_linux_env(strip_appimage=True),
                             start_new_session=True, close_fds=True)
        except OSError:
            if backup.is_file():
                os.replace(backup, target)
            raise


def _atomic_copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix='.sotc-upd-', dir=str(dst.parent))
    os.close(fd)
    try:
        shutil.copy2(src, tmp_name)
        os.replace(tmp_name, dst)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def _atomic_symlink(target_text, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.parent / f'.sotc-sym-{os.getpid()}-{time.monotonic_ns()}'
    try:
        os.symlink(target_text, tmp)
        os.replace(tmp, dst)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def apply_tarball(new_root, bundle_root, restart=True):
    """Installs an unpacked Linux tarball bundle atomically into bundle_root with backup/rollback."""
    new_root, bundle_root = Path(new_root), Path(bundle_root)
    update_dir = bundle_root / 'update'
    update_dir.mkdir(parents=True, exist_ok=True)
    log = open(update_dir / 'update.log', 'a', encoding='utf-8')

    def note(text):
        log.write(time.strftime('%Y-%m-%d %H:%M:%S ') + text + '\n')
        log.flush()

    backup = update_dir / 'backup'
    shutil.rmtree(backup, ignore_errors=True)
    done = []  # (installed path, backup path or None)
    ok = False
    try:
        if not (new_root / 'AppRun').is_file() or not (new_root / 'usr' / 'share' / 'sotc-pc' / 'bin' / 'bb-probe').is_file():
            raise ValueError(f'{new_root} is not a SotC-PC Linux bundle')
        entries = sorted(p for p in new_root.rglob('*') if p.is_symlink() or not p.is_dir())
        for src in entries:
            rel = src.relative_to(new_root)
            if rel.parts[0] in KEEP or (rel == Path('sotc.ini') and (bundle_root / rel).exists()):
                continue
            dst = bundle_root / rel
            saved = None
            if dst.is_symlink() or dst.exists():
                saved = backup / rel
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dst, saved, follow_symlinks=False)
            done.append((dst, saved))
            if src.is_symlink():
                _atomic_symlink(os.readlink(src), dst)
            else:
                _atomic_copy(src, dst)
        note(f'updated linux tarball: {len(done)} files from {new_root}')
        ok = True
    except Exception as error:
        note(f'FAILED linux tarball: {error!r}; restoring {len(done)} files')
        for dst, saved in reversed(done):
            try:
                if saved and saved.is_symlink():
                    _atomic_symlink(os.readlink(saved), dst)
                elif saved and saved.exists():
                    _atomic_copy(saved, dst)
                elif dst.is_symlink() or dst.exists():
                    dst.unlink()
            except OSError as restore_error:
                note(f'could not restore {dst}: {restore_error!r}')
        (update_dir / 'failed').write_text(str(error), encoding='utf-8')
    log.close()
    if ok and restart and (bundle_root / 'AppRun').is_file():
        subprocess.Popen([str(bundle_root / 'AppRun')], cwd=str(bundle_root),
                         env=_clean_linux_env(strip_appimage=False),
                         start_new_session=True, close_fds=True)
    return ok


def start_applier(new_root, port_dir):
    """Copies the running launcher to update/applier and starts it with --apply-update; the
    caller then closes. Only for the frozen launcher (SotC.exe + _internal/)."""
    exe = Path(sys.executable).resolve()
    applier = port_dir / 'update' / 'applier'
    shutil.rmtree(applier, ignore_errors=True)
    applier.mkdir(parents=True)
    shutil.copy2(exe, applier / exe.name)
    internal = exe.parent / '_internal'
    if internal.is_dir():
        shutil.copytree(internal, applier / '_internal')
    flags = getattr(subprocess, 'DETACHED_PROCESS', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)
    subprocess.Popen([str(applier / exe.name), '--apply-update', str(new_root), str(port_dir),
                      str(os.getpid())], cwd=str(applier), creationflags=flags, close_fds=True)


def _wait_for_exit(pid, seconds=60):
    if not pid or os.name != 'nt':
        return
    SYNCHRONIZE = 0x00100000
    handle = ctypes.windll.kernel32.OpenProcess(SYNCHRONIZE, False, pid)
    if handle:
        ctypes.windll.kernel32.WaitForSingleObject(handle, seconds * 1000)
        ctypes.windll.kernel32.CloseHandle(handle)


def _copy(src, dst):
    # A file may stay locked for a moment (antivirus scan of the new exe): retry for ~10 s.
    for attempt in range(20):
        try:
            shutil.copy2(src, dst)
            return
        except PermissionError:
            if attempt == 19:
                raise
            time.sleep(0.5)


def apply_update(new_root, port_dir, pid=0, restart=True):
    """Copies new_root over port_dir (see the module docstring). Returns True on success."""
    new_root, port_dir = Path(new_root), Path(port_dir)
    update_dir = port_dir / 'update'
    update_dir.mkdir(parents=True, exist_ok=True)
    log = open(update_dir / 'update.log', 'a', encoding='utf-8')

    def note(text):
        log.write(time.strftime('%Y-%m-%d %H:%M:%S ') + text + '\n')
        log.flush()

    _wait_for_exit(pid)
    backup = update_dir / 'backup'
    shutil.rmtree(backup, ignore_errors=True)
    done = []  # (installed file, its backup or None)
    ok = False
    try:
        if not (new_root / 'SotC.exe').is_file():
            raise ValueError(f'{new_root} is not a SotC-PC folder')
        for src in sorted(p for p in new_root.rglob('*') if p.is_file()):
            rel = src.relative_to(new_root)
            if rel.parts[0] in KEEP or (rel == Path('sotc.ini') and (port_dir / rel).exists()):
                continue
            dst = port_dir / rel
            saved = None
            if dst.exists():
                saved = backup / rel
                saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(dst, saved)
            done.append((dst, saved))
            dst.parent.mkdir(parents=True, exist_ok=True)
            _copy(src, dst)
        note(f'updated: {len(done)} files from {new_root}')
        ok = True
    except Exception as error:  # put every replaced file back
        note(f'FAILED: {error!r}; restoring {len(done)} files')
        for dst, saved in reversed(done):
            try:
                if saved:
                    _copy(saved, dst)
                elif dst.exists():
                    dst.unlink()
            except OSError as restore_error:
                note(f'could not restore {dst}: {restore_error!r}')
        (update_dir / 'failed').write_text(str(error), encoding='utf-8')
    log.close()
    if restart and (port_dir / 'SotC.exe').is_file():
        flags = getattr(subprocess, 'DETACHED_PROCESS', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)
        subprocess.Popen([str(port_dir / 'SotC.exe')], cwd=str(port_dir), creationflags=flags, close_fds=True)
    return ok


def cleanup(port_dir):
    """At launcher start: the error of a failed update (or None), and staging files removed."""
    update_dir = update_dir_for(port_dir)
    if not update_dir.exists():
        return None
    failed = update_dir / 'failed'
    error = failed.read_text(encoding='utf-8', errors='replace') if failed.is_file() else None
    names = ['new', 'applier', 'backup', 'failed']
    names += [p.name for p in update_dir.glob('*.part')]
    for name in names:
        path = update_dir / name
        if path.is_dir():
            shutil.rmtree(path, ignore_errors=True)  # the applier may still be closing
        elif path.exists():
            try:
                path.unlink()
            except OSError:
                pass
    return error
