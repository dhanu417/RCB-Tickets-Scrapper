# Ticket Availability Scraper

This project is a web application that scrapes ticket availability from the Royal Challengers Bangalore (RCB) website and an Instagram page. It also features a blog for announcing ticket booking times.

## Project Structure

```
ticket-availability-scraper
├── src
│   ├── main.py                # Entry point of the application
│   ├── scrapers               # Contains web scraping logic
│   │   ├── __init__.py
│   │   ├── rcb_scraper.py     # Scraper for RCB ticket availability
│   │   └── instagram_scraper.py # Scraper for Instagram posts
│   ├── blog                   # Blog functionality
│   │   ├── __init__.py
│   │   ├── models.py          # Blog post model
│   │   └── routes.py          # Blog routes
│   ├── database               # Database connection and operations
│   │   ├── __init__.py
│   │   └── db.py              # Database functions
│   └── utils                  # Utility functions
│       ├── __init__.py
│       └── helpers.py         # Helper functions
├── templates                  # HTML templates
│   ├── base.html              # Base template
│   ├── blog.html              # Blog posts template
│   └── availability.html       # Ticket availability template
├── requirements.txt           # Project dependencies
├── config.py                  # Configuration settings
└── README.md                  # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ticket-availability-scraper
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python src/main.py
   ```

2. Access the blog and ticket availability features through your web browser at `http://localhost:5000`.

## Features

- **Ticket Availability Scraper**: Automatically checks for ticket availability on the RCB website.
- **Instagram Scraper**: Fetches the latest posts from a specified Instagram page.
- **Blog**: Allows announcements regarding ticket booking times and other updates.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License

This project is licensed under the MIT License. See the LICENSE file for details.