# Deleting your Texpa data

Texpa keeps your shortcuts on your device and never sends them to VavaLabs.
Uninstalling Texpa deliberately keeps your shortcuts, so that a reinstall
does not lose them. To remove everything Texpa has stored:

1. **Keep a copy of anything you want.** In Texpa, open *App settings* and
   choose *Export* under *Export and import shortcuts* to save your shortcuts
   to a file. You can bring them back later with *Import*.
2. **Quit Texpa.** Close Settings and choose *Exit* from the Texpa icon in the
   notification area.
3. **Uninstall Texpa.** Open *Settings > Apps > Installed apps* in Windows,
   find Texpa, and choose *Uninstall*.
4. **Delete your shortcuts and settings.** Press `Win + R`, enter
   `%APPDATA%\texpa` and delete that folder. It contains your shortcuts,
   backups, files and scripts you added, approvals, and AI settings including
   any saved API key.
5. **Delete update and backup data.** Press `Win + R`, enter
   `%LOCALAPPDATA%\Texpa` and delete that folder.
6. **Delete exported and support files.** If you exported shortcuts
   (`texpa-shortcuts-*.json`) or created support files
   (`texpa-support-*.json`), delete them from wherever you saved them.

If you used the AI feature, you may also want to revoke your API key in your
AI provider's account.

Questions: support@vavalabs.co.uk.
