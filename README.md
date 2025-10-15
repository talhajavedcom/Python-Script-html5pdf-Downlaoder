# FlipHTML5 Downloader

A simple downloader to fetch FlipHTML5 books as images and compile them into a PDF.

## Requirements

- Python 3.12+
- Virtualenv (optional)

Install dependencies:



## Usage

Edit the book path in `fliphtml5_downloader.py` (e.g., `oveaa/pcgn`) then run:



Images will be saved in a folder named after the book title and a PDF will be created in the project root.

## Notes

## Disclaimer

This project is for educational purposes only. Do not use it to infringe copyrights or terms of service. You are solely responsible for how you use this software.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Report concerns

If you believe this tool is being used to violate your rights or you have a complaint, please open an issue or contact the repository owner.

- Works with FlipHTML5 configs like `https://online.fliphtml5.com/<org>/<book>/javascript/config.js`.
- If an image URL pattern fails, the script tries alternatives automatically.
