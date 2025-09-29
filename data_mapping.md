# **Real Estate Data Migration \- Data Mapping**

This document outlines the mapping of data fields from the source system (mock REST API) to the target system (SQL Database).

Version: 1.0  
Date: 2025-09-30

| Source Field (API) | Target Field (DB) | Data Type | Transformation / Business Rules | Notes |
| :---- | :---- | :---- | :---- | :---- |
| property\_id | PropertyID | TEXT | Direct mapping. Renamed for clarity. | Primary Key. |
| address\_full | FullAddress | TEXT | Direct mapping. Renamed. | Must not be null. |
| city | City | TEXT | Direct mapping. Renamed. |  |
| state | State | TEXT | Direct mapping. Renamed. |  |
| zip\_code | ZipCode | TEXT | Direct mapping. Renamed. |  |
| property\_type | PropertyType | TEXT | Renamed. NULL values are replaced with 'Unknown'. |  |
| year\_built | YearBuilt | INTEGER | Renamed. NULL values are replaced with the median year\_built. Converted to INTEGER. |  |
| bedrooms | Bedrooms | INTEGER | Direct mapping. Renamed. |  |
| bathrooms | Bathrooms | REAL | Renamed. Rounded to 1 decimal place. |  |
| square\_footage | SquareFootage | INTEGER | Renamed. Invalid values (\<=0) are replaced with the mean of valid entries. Converted to INTEGER. |  |
| list\_price | ListPrice | INTEGER | Direct mapping. Renamed. | Must be a positive value. |
| status | Status | TEXT | Renamed. Values are standardized: For Sale & FOR\_SALE \-\> Active. |  |
| *N/A (Derived)* | PropertyAge | INTEGER | **New Field.** Calculated as CurrentYear \- YearBuilt. |  |
| *N/A (Derived)* | PricePerSqFt | REAL | **New Field.** Calculated as ListPrice / SquareFootage. Rounded to 2 decimal places. |  |
| latitude | *Not Migrated* | \- | This field is not required in the target system. |  |
| longitude | *Not Migrated* | \- | This field is not required in the target system. |  |
| last\_sold\_date | *Not Migrated* | \- | This field is not required in the target system for this phase. |  |

