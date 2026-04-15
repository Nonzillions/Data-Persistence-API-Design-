# Gender Classification API

## Overview
This API predicts the gender of a given name using the Genderize.io API.

## Endpoint
`GET /api/classify?name={name}`

## Example Response
```json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,  
    "is_confident": true,
    "processed_at": "2026-04-01T12:00:00Z"
  }
}