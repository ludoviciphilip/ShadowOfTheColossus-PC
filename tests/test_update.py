"""Launcher self-update (launcher/sotc_update.py) with a local test release."""
from paths import ROOT
import hashlib
import io
import json
import os
from pathlib import Path
import ssl
import sys
import tarfile
import tempfile
import threading
import unittest
import unittest.mock
import urllib.error
import zipfile

sys.path.insert(0, str(ROOT / 'launcher'))
import sotc_update  # noqa: E402


def release_zip(path, files):
    with zipfile.ZipFile(path, 'w') as archive:
        for name, data in files.items():
            archive.writestr(name, data)


class VersionTests(unittest.TestCase):
    def test_order(self):
        key = sotc_update.version_key
        self.assertGreater(key('0.57-opt6'), key('0.57-opt5'))
        self.assertGreater(key('0.58'), key('0.57-opt9'))
        self.assertGreater(key('v0.58-opt1'), key('0.58'))
        self.assertEqual(key('0.57-opt5'), key('v0.57-opt5'))
        self.assertEqual(key('0.79.0'), key('0.79'))
        self.assertGreater(key('0.80.0'), key('0.79.0'))

    def test_is_newer(self):
        self.assertTrue(sotc_update.is_newer({'version': '0.57-opt6'}, '0.57-opt5'))
        self.assertFalse(sotc_update.is_newer({'version': '0.57-opt5'}, '0.57-opt5'))
        self.assertFalse(sotc_update.is_newer(None, '0.57-opt5'))
        self.assertFalse(sotc_update.is_newer({'version': '0.79.0'}, '0.79'))
        self.assertTrue(sotc_update.is_newer({'version': '0.80.0'}, '0.79.0'))


class SslTests(unittest.TestCase):
    def setUp(self):
        sotc_update._context = None
        self.addCleanup(setattr, sotc_update, '_context', None)

    def test_context_verifies(self):
        context = sotc_update._ssl_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)
        self.assertIs(sotc_update._ssl_context(), context)

    def test_without_certifi(self):
        with unittest.mock.patch.dict(sys.modules, {'certifi': None}):
            context = sotc_update._ssl_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_linux_ca_bundle_loaded_without_certifi(self):
        with unittest.mock.patch.object(sys, 'platform', 'linux'), \
                unittest.mock.patch.dict(sys.modules, {'certifi': None}), \
                unittest.mock.patch('ssl.create_default_context') as mk_ctx, \
                unittest.mock.patch('os.path.isfile', side_effect=lambda p: p == '/etc/ssl/certs/ca-certificates.crt'):
            mock_ctx = unittest.mock.MagicMock()
            mk_ctx.return_value = mock_ctx
            context = sotc_update._ssl_context()
        self.assertIs(context, mock_ctx)
        mock_ctx.load_verify_locations.assert_called_once_with(cafile='/etc/ssl/certs/ca-certificates.crt')

    def test_cert_error(self):
        failure = ssl.SSLCertVerificationError(1, 'CERTIFICATE_VERIFY_FAILED')
        self.assertTrue(sotc_update.is_cert_error(failure))
        self.assertTrue(sotc_update.is_cert_error(urllib.error.URLError(failure)))
        self.assertFalse(sotc_update.is_cert_error(urllib.error.URLError(OSError('offline'))))
        self.assertFalse(sotc_update.is_cert_error(ValueError('x')))

    def test_https_gets_context(self):
        with unittest.mock.patch('urllib.request.urlopen') as urlopen:
            sotc_update._open('https://example.invalid/x', 5)
            self.assertIs(urlopen.call_args.kwargs['context'], sotc_update._ssl_context())
            sotc_update._open('http://example.invalid/x', 5)
            self.assertIsNone(urlopen.call_args.kwargs['context'])

    def test_file_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'a.json'
            path.write_text('{}')
            with sotc_update._open(path.as_uri(), 5) as response:
                self.assertEqual(response.read(), b'{}')


class DownloadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.old_url = os.environ.get('SOTC_UPDATE_URL')
        self.addCleanup(self.restore_url)

    def restore_url(self):
        if self.old_url is None:
            os.environ.pop('SOTC_UPDATE_URL', None)
        else:
            os.environ['SOTC_UPDATE_URL'] = self.old_url

    def publish(self, files, digest=None, size=None):
        zip_path = self.dir / 'SotC-PC.zip'
        release_zip(zip_path, files)
        data = zip_path.read_bytes()
        meta = {'tag_name': 'v9.99-opt1', 'name': 'test', 'body': 'notes', 'html_url': 'about:blank',
                'assets': [{'name': 'SotC-PC.zip', 'browser_download_url': zip_path.as_uri(),
                            'size': len(data) if size is None else size,
                            'digest': 'sha256:' + (digest or hashlib.sha256(data).hexdigest())}]}
        (self.dir / 'latest.json').write_text(json.dumps(meta))
        os.environ['SOTC_UPDATE_URL'] = (self.dir / 'latest.json').as_uri()
        return sotc_update.latest_release()

    def test_good_release(self):
        release = self.publish({'SotC-PC/SotC.exe': b'exe', 'SotC-PC/bin/a.dll': b'dll'})
        self.assertEqual(release['version'], '9.99-opt1')
        new = sotc_update.download(release, self.dir / 'update')
        self.assertEqual((new / 'bin' / 'a.dll').read_bytes(), b'dll')
        self.assertFalse((self.dir / 'update' / 'SotC-PC.zip.part').exists())

    def test_bad_digest(self):
        release = self.publish({'SotC-PC/SotC.exe': b'exe'}, digest='0' * 64)
        with self.assertRaisesRegex(ValueError, 'SHA-256'):
            sotc_update.download(release, self.dir / 'update')

    def test_bad_size(self):
        release = self.publish({'SotC-PC/SotC.exe': b'exe'}, size=1)
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            sotc_update.download(release, self.dir / 'update')

    def test_wrong_layout(self):
        release = self.publish({'Other/SotC.exe': b'exe'})
        with self.assertRaisesRegex(ValueError, 'not a SotC-PC release'):
            sotc_update.download(release, self.dir / 'update')

    def test_path_escape(self):
        release = self.publish({'SotC-PC/SotC.exe': b'exe', 'SotC-PC/../evil.txt': b'x'})
        with self.assertRaisesRegex(ValueError, 'unexpected path'):
            sotc_update.download(release, self.dir / 'update')


class ApplyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.port, self.new = root / 'port', root / 'new' / 'SotC-PC'
        for base, files in ((self.port, {'SotC.exe': b'old exe', 'bin/a.dll': b'old dll', 'sotc.ini': b'mine',
                                         'user/save.dat': b'save', 'extra.txt': b'kept'}),
                            (self.new, {'SotC.exe': b'new exe', 'bin/a.dll': b'new dll', 'bin/b.dll': b'added',
                                        'sotc.ini': b'default', 'user/save.dat': b'overwritten?'})):
            for name, data in files.items():
                path = base / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)

    def test_apply_keeps_user_files(self):
        self.assertTrue(sotc_update.apply_update(self.new, self.port, restart=False))
        read = lambda name: (self.port / name).read_bytes()  # noqa: E731
        self.assertEqual(read('SotC.exe'), b'new exe')
        self.assertEqual(read('bin/a.dll'), b'new dll')
        self.assertEqual(read('bin/b.dll'), b'added')
        self.assertEqual(read('sotc.ini'), b'mine')
        self.assertEqual(read('user/save.dat'), b'save')
        self.assertEqual(read('extra.txt'), b'kept')
        self.assertIsNone(sotc_update.cleanup(self.port))
        self.assertFalse((self.port / 'update' / 'backup').exists())

    def test_failure_restores_everything(self):
        # bin/c.dll cannot be written (a folder of that name is in the way) after SotC.exe and
        # bin/a.dll were already replaced: both come back and the added bin/b.dll goes.
        (self.new / 'bin' / 'c.dll').write_bytes(b'blocked')
        (self.port / 'bin' / 'c.dll').mkdir()
        self.assertFalse(sotc_update.apply_update(self.new, self.port, restart=False))
        self.assertEqual((self.port / 'SotC.exe').read_bytes(), b'old exe')
        self.assertEqual((self.port / 'bin' / 'a.dll').read_bytes(), b'old dll')
        self.assertFalse((self.port / 'bin' / 'b.dll').exists())
        self.assertIn('', sotc_update.cleanup(self.port))  # the error is reported once
        self.assertIsNone(sotc_update.cleanup(self.port))


class NotesTests(unittest.TestCase):
    def test_no_english_section(self):
        body = '  Correções de áudio.\n\n## Detalhes\nMais texto.  '
        self.assertEqual(sotc_update.notes_for(body, True), body.strip())
        self.assertEqual(sotc_update.notes_for(body, False), body.strip())
        self.assertEqual(sotc_update.notes_for('', True), '')

    def test_english_at_end(self):
        body = 'Correções.\n- item\n\n## English\nFixes.\n- item\n'
        self.assertEqual(sotc_update.notes_for(body, False), 'Correções.\n- item')
        self.assertEqual(sotc_update.notes_for(body, True), 'Fixes.\n- item')

    def test_english_then_portuguese(self):
        body = 'Intro\n## English\nFixes.\n### Details\nMore.\n## Português\nCorreções.'
        self.assertEqual(sotc_update.notes_for(body, True), 'Fixes.\n### Details\nMore.')
        self.assertEqual(sotc_update.notes_for(body, False), 'Intro')

    def test_heading_variants(self):
        for heading in ('## English', '## english:', '## In English  ', '## English version:', '##  ENGLISH'):
            body = f'PT\n{heading}\nEN'
            self.assertEqual(sotc_update.notes_for(body, True), 'EN', heading)
            self.assertEqual(sotc_update.notes_for(body, False), 'PT', heading)
        for heading in ('# English', '### English', '## English fixes', 'Text ## English'):
            body = f'PT\n{heading}\nEN'
            self.assertEqual(sotc_update.notes_for(body, True), body, heading)

    def test_empty_portuguese_part(self):
        body = '\n## English\nFixes.'
        self.assertEqual(sotc_update.notes_for(body, False), body.strip())
        self.assertEqual(sotc_update.notes_for(body, True), 'Fixes.')


def _write_tar_gz(path, files, symlinks=()):
    with tarfile.open(path, 'w:gz') as archive:
        for name, (data, mode) in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mode = mode
            archive.addfile(info, io.BytesIO(data))
        for name, target in symlinks:
            info = tarfile.TarInfo(name)
            info.type = tarfile.SYMTYPE
            info.linkname = target
            archive.addfile(info)


class LinuxAppImageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.appimage = self.dir / 'SotC-PC-linux-x86_64.AppImage'
        self.appimage.write_bytes(b'\x7fELF\x02\x01\x01\x00AI\x02\x00old-appimage')
        os.chmod(self.appimage, 0o755)
        self.old_url = os.environ.get('SOTC_UPDATE_URL')
        self.old_appimage = os.environ.get('APPIMAGE')
        self.addCleanup(self._restore_env)
        os.environ['APPIMAGE'] = str(self.appimage)

    def _restore_env(self):
        for k, v in (('SOTC_UPDATE_URL', self.old_url), ('APPIMAGE', self.old_appimage)):
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def _publish(self, payload, digest=None):
        asset_path = self.dir / 'new.AppImage'
        asset_path.write_bytes(payload)
        meta = {
            'tag_name': 'v0.80.0', 'name': 'v0.80.0', 'body': 'Notas\n## English\nNotes',
            'html_url': 'https://example.invalid/rel',
            'assets': [{'name': sotc_update.APPIMAGE_ASSET, 'browser_download_url': asset_path.as_uri(),
                        'size': len(payload),
                        'digest': 'sha256:' + (digest or hashlib.sha256(payload).hexdigest())}],
        }
        (self.dir / 'latest.json').write_text(json.dumps(meta))
        os.environ['SOTC_UPDATE_URL'] = (self.dir / 'latest.json').as_uri()
        with unittest.mock.patch.object(sys, 'platform', 'linux'):
            return sotc_update.latest_release()

    def test_download_verify_apply_and_cleanup(self):
        valid = b'\x7fELF\x02\x01\x01\x00AI\x02\x00new-appimage'
        with unittest.mock.patch.object(sys, 'platform', 'linux'):
            self.assertEqual(sotc_update.install_kind(), 'appimage')
            self.assertTrue(sotc_update.can_update())
            release = self._publish(valid)
            self.assertEqual(release['kind'], 'appimage')
            upd_dir = sotc_update.update_dir_for(self.dir / 'unused')
            self.assertEqual(upd_dir, self.dir / '.sotc-update')
            stages = []
            staged = sotc_update.download(release, upd_dir, stage=stages.append)
            self.assertEqual(stages, ['verify'])
            self.assertEqual(staged.read_bytes(), valid)
            with unittest.mock.patch('subprocess.Popen') as popen:
                sotc_update.apply_appimage(staged)
            popen.assert_called_once()
            self.assertEqual(self.appimage.read_bytes(), valid)
            self.assertTrue((self.dir / 'SotC-PC-linux-x86_64.AppImage.old').is_file())
            (upd_dir / 'test.part').write_bytes(b'x')
            self.assertIsNone(sotc_update.cleanup(self.dir / 'unused'))
            self.assertFalse((upd_dir / 'test.part').exists())

    def test_rejects_bad_magic_and_restores_on_relaunch_error(self):
        with unittest.mock.patch.object(sys, 'platform', 'linux'):
            bad_release = self._publish(b'not-an-appimage')
            upd_dir = sotc_update.update_dir_for(self.dir / 'unused')
            with self.assertRaisesRegex(ValueError, 'not an AppImage'):
                sotc_update.download(bad_release, upd_dir)
            good_release = self._publish(b'\x7fELF\x02\x01\x01\x00AI\x02\x00next')
            staged = sotc_update.download(good_release, upd_dir)
            with unittest.mock.patch('subprocess.Popen', side_effect=OSError('exec failed')):
                with self.assertRaises(OSError):
                    sotc_update.apply_appimage(staged)
            self.assertIn(b'old-appimage', self.appimage.read_bytes())

    def test_cancel_aborts_and_removes_part(self):
        with unittest.mock.patch.object(sys, 'platform', 'linux'):
            release = self._publish(b'\x7fELF\x02\x01\x01\x00AI\x02\x00cancel')
            upd_dir = sotc_update.update_dir_for(self.dir / 'unused')
            cancel = threading.Event()
            cancel.set()
            with self.assertRaises(sotc_update.UpdateCancelled):
                sotc_update.download(release, upd_dir, cancel_event=cancel)
            self.assertFalse((upd_dir / (sotc_update.APPIMAGE_ASSET + '.part')).exists())


class LinuxTarballTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.bundle = self.dir / 'SotC-PC'
        self.port_dir = self.bundle / 'usr' / 'share' / 'sotc-pc'
        (self.port_dir / 'bin').mkdir(parents=True)
        (self.bundle / 'AppRun').write_text('#!/bin/sh\n', encoding='utf-8')
        os.chmod(self.bundle / 'AppRun', 0o755)
        (self.port_dir / 'bin' / 'bb-probe').write_bytes(b'old-probe')
        (self.bundle / 'sotc.ini').write_text('BB_FULLSCREEN=1\n', encoding='utf-8')
        (self.bundle / 'user').mkdir()
        (self.bundle / 'user' / 'save.dat').write_bytes(b'keep-save')
        os.symlink('AppRun', self.bundle / 'SotC-PC')
        self.old_url = os.environ.get('SOTC_UPDATE_URL')
        self.old_appimage = os.environ.get('APPIMAGE')
        os.environ.pop('APPIMAGE', None)
        self.addCleanup(self._restore_env)

    def _restore_env(self):
        for k, v in (('SOTC_UPDATE_URL', self.old_url), ('APPIMAGE', self.old_appimage)):
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    def _publish(self, files, symlinks=(('SotC-PC/SotC-PC', 'AppRun'),), digest=None):
        tar_path = self.dir / sotc_update.TARBALL_ASSET
        _write_tar_gz(tar_path, files, symlinks=symlinks)
        data = tar_path.read_bytes()
        meta = {
            'tag_name': 'v0.80.0', 'name': 'v0.80.0', 'body': 'Linux notes',
            'html_url': 'https://example.invalid/rel',
            'assets': [{'name': sotc_update.TARBALL_ASSET, 'browser_download_url': tar_path.as_uri(),
                        'size': len(data),
                        'digest': 'sha256:' + (digest or hashlib.sha256(data).hexdigest())}],
        }
        (self.dir / 'latest.json').write_text(json.dumps(meta))
        os.environ['SOTC_UPDATE_URL'] = (self.dir / 'latest.json').as_uri()
        with unittest.mock.patch.object(sys, 'platform', 'linux'), unittest.mock.patch.object(sys, 'frozen', False, create=True):
            return sotc_update.latest_release(port_dir=self.port_dir)

    def test_detect_download_apply_and_rollback(self):
        with unittest.mock.patch.object(sys, 'platform', 'linux'), unittest.mock.patch.object(sys, 'frozen', False, create=True):
            self.assertEqual(sotc_update.running_portable_linux(self.port_dir), self.bundle.resolve())
            self.assertTrue(sotc_update.can_update(self.port_dir))
            ok, _target = sotc_update.is_writable_target(self.port_dir)
            self.assertTrue(ok)
            release = self._publish({
                'SotC-PC/AppRun': (b'#!/bin/sh\necho new\n', 0o755),
                'SotC-PC/sotc.ini': (b'DEFAULT=1\n', 0o644),
                'SotC-PC/user/save.dat': (b'overwrite?', 0o644),
                'SotC-PC/usr/share/sotc-pc/bin/bb-probe': (b'new-probe', 0o755),
                'SotC-PC/usr/share/sotc-pc/bin/new-file': (b'added', 0o644),
            })
            self.assertEqual(release['kind'], 'tarball')
            upd_dir = sotc_update.update_dir_for(self.port_dir)
            new_root = sotc_update.download(release, upd_dir)
            self.assertTrue(sotc_update.apply_tarball(new_root, self.bundle, restart=False))
            self.assertEqual((self.port_dir / 'bin' / 'bb-probe').read_bytes(), b'new-probe')
            self.assertEqual((self.port_dir / 'bin' / 'new-file').read_bytes(), b'added')
            self.assertEqual((self.bundle / 'sotc.ini').read_text(encoding='utf-8'), 'BB_FULLSCREEN=1\n')
            self.assertEqual((self.bundle / 'user' / 'save.dat').read_bytes(), b'keep-save')
            self.assertEqual(os.readlink(self.bundle / 'SotC-PC'), 'AppRun')
            self.assertIsNone(sotc_update.cleanup(self.port_dir))

            # Rollback test: download next release where bin/blocked collides with an existing directory.
            next_release = self._publish({
                'SotC-PC/AppRun': (b'#!/bin/sh\necho newer\n', 0o755),
                'SotC-PC/usr/share/sotc-pc/bin/bb-probe': (b'newer-probe', 0o755),
                'SotC-PC/usr/share/sotc-pc/bin/blocked': (b'x', 0o644),
            })
            new_root2 = sotc_update.download(next_release, upd_dir)
            (self.port_dir / 'bin' / 'blocked').mkdir()
            self.assertFalse(sotc_update.apply_tarball(new_root2, self.bundle, restart=False))
            self.assertEqual((self.port_dir / 'bin' / 'bb-probe').read_bytes(), b'new-probe')
            err = sotc_update.cleanup(self.port_dir)
            self.assertIsNotNone(err)
            self.assertIsNone(sotc_update.cleanup(self.port_dir))

    def test_rejects_bad_tarball_paths_and_git_checkout(self):
        with unittest.mock.patch.object(sys, 'platform', 'linux'), unittest.mock.patch.object(sys, 'frozen', False, create=True):
            escape = self._publish({
                'SotC-PC/AppRun': (b'x', 0o755),
                'SotC-PC/usr/share/sotc-pc/bin/bb-probe': (b'x', 0o755),
                'SotC-PC/../evil': (b'x', 0o644),
            })
            with self.assertRaisesRegex(ValueError, 'unexpected path'):
                sotc_update.download(escape, self.dir / 'u1')
            bad_sym = self._publish(
                {'SotC-PC/AppRun': (b'x', 0o755), 'SotC-PC/usr/share/sotc-pc/bin/bb-probe': (b'x', 0o755)},
                symlinks=(('SotC-PC/evil', '/etc/passwd'),),
            )
            with self.assertRaisesRegex(ValueError, 'unexpected path'):
                sotc_update.download(bad_sym, self.dir / 'u2')
            (self.bundle / '.git').mkdir()
            self.assertIsNone(sotc_update.running_portable_linux(self.port_dir))

    def test_source_checkout_finds_linux_asset_without_zip(self):
        tar_path = self.dir / sotc_update.TARBALL_ASSET
        _write_tar_gz(tar_path, {'SotC-PC/AppRun': (b'x', 0o755),
                                 'SotC-PC/usr/share/sotc-pc/bin/bb-probe': (b'x', 0o755)})
        meta = {
            'tag_name': 'v0.80.0', 'name': 'v0.80.0', 'body': 'Notes', 'html_url': 'about:blank',
            'assets': [{'name': sotc_update.TARBALL_ASSET, 'browser_download_url': tar_path.as_uri(),
                        'size': tar_path.stat().st_size, 'digest': ''}],
        }
        (self.dir / 'latest.json').write_text(json.dumps(meta))
        os.environ['SOTC_UPDATE_URL'] = (self.dir / 'latest.json').as_uri()
        with unittest.mock.patch.object(sys, 'platform', 'linux'), unittest.mock.patch.object(sys, 'frozen', False, create=True):
            rel = sotc_update.latest_release(port_dir=ROOT)
            self.assertIsNotNone(rel)
            self.assertEqual(rel['asset_name'], sotc_update.TARBALL_ASSET)
            self.assertEqual(rel['kind'], 'tarball')


if __name__ == '__main__':
    unittest.main()
