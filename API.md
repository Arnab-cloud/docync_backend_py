# Document Sync API

## Endpoints

### 1. Create Document
**POST** `/api/documents`

**Request:**
```json
{
  "title": "My Document",
  "id": 123
}
```

**Response (201):**
```json
{
  "id": 123
}
```

### 2. Get Document
**GET** `/api/documents/{docId}`

**Response (200):**
```json
{
  "id": 123,
  "title": "My Document",
  "content": "# Hello\nWorld",
  "version": 5
}
```

### 3. Rename Document
**PUT** `/api/documents/{docId}/title`

**Request:**
```json
{
  "title": "New Title"
}
```

**Response (200):**
```json
{
  "success": true
}
```

### 4. Sync Document
**POST** `/api/sync`

**Request:**
```json
{
  "docId": 123,
  "baseVersion": 5,
  "changes": [
    {
      "from": 0,
      "to": 5,
      "insertedText": "Hello"
    }
  ]
}
```

**Response (200):**
```json
{
  "success": true,
  "newVersion": 6,
  "content": "Hello\nWorld"
}
```

## Error Responses
- **400** - Invalid payload
- **404** - Document not found
- **409** - Client out of sync (sync endpoint only)