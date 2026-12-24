# Local Unity compile-time references

Run `python tools/extract-unity-refs.py "/path/to/MUNK 0.1.0.apk_Decompiler.com.zip"`
from the repository root.

The script extracts four Unity **dummy** assemblies from the supplied decompiler export into
this directory. These files provide compile-time metadata for the menu component. Their
method bodies are placeholders: they are not real Unity runtime assemblies, must not be
copied onto the Quest, and do not establish that the built mod is loadable.

The files are deliberately not committed to this public repository. The `.gitignore`
excludes local DLLs.
