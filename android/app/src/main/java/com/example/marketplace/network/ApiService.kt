package com.example.marketplace.network

import com.example.marketplace.models.*
import retrofit2.Response
import retrofit2.http.*

interface ApiService {

    @POST("api/auth/register")
    suspend fun register(@Body user: UserCreate): Response<UserResponse>

    // FastAPI's OAuth2PasswordRequestForm requires form-urlencoded data
    @FormUrlEncoded
    @POST("api/auth/login")
    suspend fun login(
        @Field("username") username: String,
        @Field("password") password: String
    ): Response<AuthToken>

    @GET("api/products/")
    suspend fun getProducts(): Response<List<ProductResponse>>

    @GET("api/products/{id}")
    suspend fun getProduct(@Path("id") id: String): Response<ProductResponse>

    @POST("api/products/")
    suspend fun createProduct(
        @Header("Authorization") token: String,
        @Body product: ProductCreate
    ): Response<ProductResponse>

    @POST("api/orders/")
    suspend fun createOrder(
        @Header("Authorization") token: String,
        @Body order: OrderCreate
    ): Response<OrderResponse>
}
