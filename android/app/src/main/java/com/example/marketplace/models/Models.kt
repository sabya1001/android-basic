package com.example.marketplace.models

import com.google.gson.annotations.SerializedName

data class UserCreate(
    val username: String,
    val password: String,
    val role: String // "merchant" or "customer"
)

data class UserResponse(
    val id: String,
    val username: String,
    val role: String,
    @SerializedName("created_at") val createdAt: String
)

data class AuthToken(
    @SerializedName("access_token") val accessToken: String,
    @SerializedName("token_type") val tokenType: String
)

data class ProductResponse(
    val id: String,
    val title: String,
    val description: String?,
    val price: Double,
    @SerializedName("image_url") val imageUrl: String?,
    @SerializedName("merchant_id") val merchantId: String,
    @SerializedName("created_at") val createdAt: String
)

data class ProductCreate(
    val title: String,
    val description: String?,
    val price: Double,
    @SerializedName("image_url") val imageUrl: String?
)

data class OrderCreate(
    @SerializedName("product_id") val productId: String
)

data class OrderResponse(
    val id: String,
    @SerializedName("customer_id") val customerId: String,
    @SerializedName("product_id") val productId: String,
    val status: String,
    @SerializedName("created_at") val createdAt: String
)
