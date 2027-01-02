# Search the catalogue offline

While online, open [release v1.1.0](https://github.com/cyberazy/appsec-research-library/releases/tag/v1.1.0).
Choose **library-v1.1.0.zip** under Assets. The automatic Source code archives
lack the ready-to-use index. Follow the [release verification guide](../CONTRIBUTING.md#review-and-release)
before extracting. Stop if verification fails.

1. Extract the verified ZIP into a new empty folder. Open a terminal in the folder
   where `index.html`, `app.js` and `citations.json` sit together.
2. With Python 3 installed, run the following command. Use `python3` or `py -3`
   if that is how you launch Python.

   ```sh
   python -m http.server 8000 --bind 127.0.0.1
   ```

3. Disconnect from the Internet and open <http://127.0.0.1:8000/> in a browser.
   Leave the terminal running. Opening the HTML file directly can block access
   to the JSON data.
4. Search for `security` and select **2025** under **Publication year**.
   In v1.1.0 the count goes from 716 to 43 to 17. The BibTeX, JSON and statistics
   downloads work locally. Original articles, GitHub pages and view history need
   an Internet connection.
5. Press **Ctrl+C** in the terminal to stop the server.

If you see a directory listing, the wrong page or a missing JSON file, stop
the server. Check the folder with `dir` (Windows) or `ls` (macOS/Linux).
Change into the extracted folder containing the three files above, restart
the server and reload. Serve only that folder to avoid exposing unrelated files.
