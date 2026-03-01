"""
API Documentation Generator
Swagger/OpenAPI documentation for OWASP Scanner API
"""

API_DOCS = {
    "openapi": "3.0.0",
    "info": {
        "title": "OWASP Security Scanner API",
        "description": "RESTful API for automated web security scanning",
        "version": "2.0.0",
        "contact": {
            "name": "API Support",
            "email": "support@example.com"
        }
    },
    "servers": [
        {
            "url": "http://localhost:5000",
            "description": "Development server"
        }
    ],
    "paths": {
        "/api/health": {
            "get": {
                "summary": "Health Check",
                "description": "Check if the API is running",
                "responses": {
                    "200": {
                        "description": "API is healthy",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "status": {
                                            "type": "string",
                                            "example": "healthy"
                                        },
                                        "service": {
                                            "type": "string",
                                            "example": "OWASP Scanner API"
                                        },
                                        "version": {
                                            "type": "string",
                                            "example": "2.0"
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/api/scan": {
            "post": {
                "summary": "Scan Website",
                "description": "Perform security scan on target URL",
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": {
                                "type": "object",
                                "required": ["url"],
                                "properties": {
                                    "url": {
                                        "type": "string",
                                        "description": "Target URL to scan",
                                        "example": "http://testphp.vulnweb.com"
                                    }
                                }
                            }
                        }
                    }
                },
                "responses": {
                    "200": {
                        "description": "Scan completed successfully",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "status": {
                                            "type": "string",
                                            "example": "success"
                                        },
                                        "data": {
                                            "type": "object",
                                            "properties": {
                                                "target": {"type": "string"},
                                                "scan_time": {"type": "string"},
                                                "summary": {
                                                    "type": "object",
                                                    "properties": {
                                                        "total_vulnerabilities": {"type": "integer"},
                                                        "high_severity": {"type": "integer"},
                                                        "medium_severity": {"type": "integer"}
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    },
                    "400": {
                        "description": "Invalid request",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "status": {
                                            "type": "string",
                                            "example": "error"
                                        },
                                        "error": {
                                            "type": "string",
                                            "example": "URL diperlukan dalam request body"
                                        }
                                    }
                                }
                            }
                        }
                    },
                    "500": {
                        "description": "Internal server error",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "status": {"type": "string"},
                                        "error": {"type": "string"}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}


def get_api_docs():
    """Return API documentation"""
    return API_DOCS
