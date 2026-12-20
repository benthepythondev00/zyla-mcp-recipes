# Cars.com Used Vehicle Deals through Zyla API Hub

> Cars Com Used Vehicle Listings and Deals API returns structured JSON rows through the Zyla API Hub gateway. Send your Zyla API key as `Authorization: Bearer $ZYLA_API_KEY`; every parameter is a query parameter. The same endpoint is available as the `call_api` tool on the hosted MCP server at https://mcp.zylalabs.com/mcp.

- Zyla API page: https://zylalabs.com/api-marketplace/automotive+%26+vehicle+data/cars+com+used+vehicle+listings+and+deals+api/15816
- Category: Automotive & Vehicle Data
- Gateway endpoint: `GET https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45766/search-cars-com-vehicle-listings`
- API ID: `15816`; endpoint ID: `45766`
- Billing: $0.026871 per successful call. Failed calls are free. 8-day trial.
- Monthly plans: Basic $24.99/mo (2,418 requests), Pro $49.99/mo (4,838 requests), ProPlus $99.99/mo (9,677 requests)
- OpenAPI 3.1: [`openapi/cars-com-scraper.json`](../openapi/cars-com-scraper.json)

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `dealRating` | string | no | Keep only these Cars.com deal ratings, comma separated: great_deal, good_deal, fair_deal, high_price (up to 10). |
| `includeFlipScore` | string | no | true or false: include the 0-100 flip score that ranks resale opportunity. |
| `includeDealerInfo` | string | no | true or false: include the dealer name, rating, review count, phone and location. |
| `includePhotos` | string | no | true or false: include up to 15 photo URLs for each listing. |
| `maxListings` | number | no | Number of vehicle listings to return per call, from 1 to 20. |
| `zipCode` | string | no | Five-digit US ZIP code used as the center of the search area. |
| `maxMileage` | number | no | Maximum odometer reading in miles, from 0 to 300000. |
| `maxPrice` | number | no | Maximum listing price in US dollars, from 0 to 10000000. |
| `minPrice` | number | no | Minimum listing price in US dollars, from 0 to 10000000. |
| `maxYear` | number | no | Newest model year to include, from 1990 to 2026. |
| `minYear` | number | no | Oldest model year to include, from 1990 to 2026. |
| `model` | string | no | Optional model slug for the make, such as x5, camry or f-150. |
| `make` | string | no | Vehicle make slug such as bmw, toyota or ford; leave empty for every make. |
| `stockType` | string | no | Stock type to search: all, new, used or cpo for certified pre-owned. |
| `searchRadius` | number | no | Search radius around the ZIP code in miles, from 10 to 500. |

## Copy-paste curl

```bash
curl -sS "https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45766/search-cars-com-vehicle-listings?zipCode=90210&searchRadius=50&stockType=used&make=bmw&model=x5&minYear=2019&maxYear=2026&minPrice=15000&maxPrice=45000&maxMileage=60000&dealRating=great_deal%2Cgood_deal&maxListings=1&includePhotos=false&includeDealerInfo=true&includeFlipScore=true" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

## Live JSON output (2026-12-20)

Captured from a live call with the exact parameters above. The raw response is saved at [`examples/cars-com-deals.json`](../examples/cars-com-deals.json).

```json
[
  {
    "url": "https://www.cars.com/vehicledetail/faedec2b-0c40-4d69-aa83-bf44aa7f47b0/",
    "source": "cars.com",
    "scraped_at": "2026-12-20T02:47:49.535436+00:00",
    "listing_id": "faedec2b-0c40-4d69-aa83-bf44aa7f47b0",
    "title": "USED 2024 BMW X5 xDrive40i",
    "year": 2024,
    "make": "BMW",
    "model_trim": "X5 xDrive40i",
    "price": 42913,
    "msrp": 0,
    "mileage": 33503,
    "stock_type": "used",
    "deal_rating": "great_deal",
    "price_vs_market": 3859,
    "average_market_price": 46772,
    "vin": "5UX23EU01R9U22311",
    "stock_number": "P11639",
    "body_style": "SUV",
    "exterior_color": "Skyscraper Grey Metallic",
    "interior_color": "Black",
    "transmission": "Automatic",
    "drivetrain": "All-wheel Drive",
    "engine": "3L I-6 direct injection, DOHC, Double VANOS variable valve contr",
    "fuel_type": "Gasoline",
    "city_mpg": 23,
    "highway_mpg": 27,
    "home_delivery": true,
    "virtual_appointments": true,
    "carfax_one_owner": true,
    "carfax_no_accidents": true,
    "carfax_clean_title": true,
    "carfax_personal_use": false,
    "vehicle_history_report": "https://www.autocheck.com/vehiclehistory/?vin=5UX23EU01R9U22311&siteID=7071",
    "days_listed": 36,
    "days_on_market": 36,
    "price_direction": "reduction!",
    "price_history": [
      {
        "description": "Listed",
        "insertedAt": "2026-11-14T11:17:12",
        "listPrice": 46016,
        "listPriceDisplay": "$46,016"
      },
      {
        "description": "-$1,101",
        "insertedAt": "2026-12-01T08:06:07",
        "listPrice": 44915,
        "listPriceDisplay": "$44,915"
      },
      {
        "description": "-$1,001",
        "insertedAt": "2026-12-08T22:18:11",
        "listPrice": 43914,
        "listPriceDisplay": "$43,914"
      },
      {
        "description": "-$1,001",
        "insertedAt": "2026-12-15T08:04:55",
        "listPrice": 42913,
        "listPriceDisplay": "$42,913"
      }
    ],
    "original_list_price": 46016,
    "price_drop_amount": 3103,
    "description": "<p><span>*Audi Fletcher Jones does not reserve, or hold advertised vehicles, all are subject to prior sale on a first come first serve basis. Customer must take delivery of the vehicle and execute all California required documentation at Audi Fletcher Jones. We reserve the right to revise price, equipment, mileage and certification status as a result of changing market conditions, manufacturer/distributor notices including recall notices, or error. All vehicle pricing expires upon close of business the same day.<br /><br />Audi Fletcher Jones presents this 2024 BMW X5 xDrive40i. This BMW has 33,500 miles and comes in a Skyscraper Grey Metallic on Black color combination. Live out of the area? Contact us to discuss convenient delivery options. (949) 791-1500</span></p> <p>UPGRADED EQUIPMENT: Parking Assistance Package, Premium Package, Climate Comfort Package, Aluminum Running Boards, Multi-Contour Seats</p> <p><span>CONDITION:<br />&ldquo;We offer a carefully curated selection of high-quality vehicles, competitively priced to deliver exceptional value.&rdquo; This vehicle has been meticulously inspected and reconditioned by factory trained technicians. Investing in state-of-the-art facilities, tools and training, our technicians go above and beyond the expectations of your pre-owned vehicle purchase.<br /></span><span><br /></span><span>ABOUT US:<br /></span><span>Audi Fletcher Jones is located at 1275 Bristol Street, in Costa Mesa California. As an authorized Audi dealer, we offer a large selection new and pre-owned vehicles. We likely have the vehicle you&rsquo;ve been searching for or contact us to find an exact configuration. If you live out of the area, ask us about our door-to-door delivery options.</span></p>",
    "private_seller": null,
    "seller_location": null,
    "dealer": {
      "id": "fa789e1f-512f-55cf-8eef-418dfdacb224",
      "name": "Audi Fletcher Jones",
      "rating": 4.6,
      "reviews": 1647,
      "phone": "(949) 891-0512",
      "website": "https://www.audifletcherjones.com/",
      "location": "Costa Mesa, CA, 92626",
      "street_address": "1275 Bristol St"
    },
    "flip_score": 96
  }
]
```

## Python and TypeScript

```bash
export ZYLA_API_KEY="your-zyla-api-key"
python3 python/zyla_recipes.py --recipe cars-com-deals
python3 python/zyla_recipes.py --recipe cars-com-deals --transport mcp
python3 python/zyla_recipes.py --recipe cars-com-deals --dry-run
node --experimental-strip-types typescript/zyla_recipes.ts --recipe cars-com-deals
```

Both scripts read `ZYLA_API_KEY`, send the same parameters on direct HTTP and MCP, and print JSON. `--dry-run` prints the request without calling the network. Override a default parameter with `--param key=value`.

## Lookup endpoint: get Cars.com listings by URL

The same API also exposes `GET https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45767/get-cars-com-listings-by-url` (endpoint ID `45767`). Paste up to 20 comma-separated Cars.com vehicle detail or filtered search URLs into `listingUrls`:

```bash
curl -sS "https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45767/get-cars-com-listings-by-url?listingUrls=https%3A%2F%2Fwww.cars.com%2Fvehicledetail%2F6c2abac3-2257-43a5-937d-503a7a2e461b%2F&maxListings=1" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `includeFlipScore` | string | no | true or false: include the 0-100 flip score that ranks resale opportunity. |
| `includeDealerInfo` | string | no | true or false: include the dealer name, rating, review count, phone and location. |
| `includePhotos` | string | no | true or false: include up to 15 photo URLs for each listing. |
| `maxListings` | number | no | Number of vehicle listings to return per call, from 1 to 20. |
| `listingUrls` | string | yes | One to 20 Cars.com links separated by commas: vehicle detail pages (/vehicledetail/...) or filtered search pages (/shopping/results/?...). |

## MCP tool call

Send this JSON-RPC `tools/call` body to https://mcp.zylalabs.com/mcp with your Zyla API key in the `Authorization` header:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "call_api",
    "arguments": {
      "api_id": 15816,
      "endpoint_id": 45766,
      "method": "GET",
      "params": {
        "zipCode": "90210",
        "searchRadius": "50",
        "stockType": "used",
        "make": "bmw",
        "model": "x5",
        "minYear": "2019",
        "maxYear": "2026",
        "minPrice": "15000",
        "maxPrice": "45000",
        "maxMileage": "60000",
        "dealRating": "great_deal,good_deal",
        "maxListings": "1",
        "includePhotos": "false",
        "includeDealerInfo": "true",
        "includeFlipScore": "true"
      }
    }
  }
}
```

Suggested prompt for an MCP client: "Use the Cars Com Used Vehicle Listings and Deals API (api_id 15816, endpoint_id 45766) to find one used BMW X5 near ZIP 90210 under $45,000 with dealRating great_deal,good_deal. Show the price, price drop, mileage and flip score."

The `search_catalog` query `cars.com used vehicle listings deals` returns this API as a top match, then `get_api_info` with `api_id` 15816 returns its endpoint ids and parameter schema. The MCP tool returns the API response data and includes the call cost as `cost_usd` (per the Zyla MCP docs). Catalog tools are free; only successful `call_api` calls use Zyla Credits or an API plan.

## Fields

| Field | Type | Meaning |
| --- | --- | --- |
| `listing_id` | string | Cars.com listing id. |
| `url` | string | Public Cars.com vehicle detail URL. |
| `title / year / make / model_trim` | string / number | Vehicle identity fields. |
| `price / msrp` | number | Current price and MSRP in US dollars (0 when not published). |
| `original_list_price / price_drop_amount` | number | First list price and the drop from it. |
| `mileage` | number | Odometer reading in miles. |
| `stock_type` | string | new, used or cpo. |
| `deal_rating` | string | Cars.com deal rating such as great_deal. |
| `price_vs_market / average_market_price` | number | Difference from market and the market average. |
| `vin` | string | Vehicle identification number. |
| `carfax_one_owner / carfax_no_accidents / carfax_clean_title` | boolean | CARFAX history flags. |
| `days_listed / days_on_market` | number | Days on market. |
| `price_history` | array | Listed price changes with timestamps. |
| `dealer` | object | Dealer name, rating, review count, phone, website and location when includeDealerInfo is true. |
| `flip_score` | number | 0 to 100 resale-opportunity score when includeFlipScore is true. |
| `description` | string | Sanitized listing description HTML. |

## Data and limits

Dealer names, phone numbers and locations are public business contact data. Each call returns up to 20 listings. The second endpoint, `45767 get-cars-com-listings-by-url`, accepts up to 20 comma-separated Cars.com vehicle or search URLs via `listingUrls`.
