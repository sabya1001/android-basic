package com.example.marketplace.repository

import com.example.marketplace.models.OrderCreate
import com.example.marketplace.models.ProductCreate
import com.example.marketplace.models.UserCreate
import com.example.marketplace.network.RetrofitClient

class MarketplaceRepository {
    private val api = RetrofitClient.apiService

    suspend fun register(user: UserCreate) = api.register(user)
    
    suspend fun login(username: String, password: String) = api.login(username, password)
    
    suspend fun getProducts() = api.getProducts()
    
    suspend fun getProduct(id: String) = api.getProduct(id)
    
    suspend fun createProduct(token: String, product: ProductCreate) = 
        api.createProduct("Bearer $token", product)
        
    suspend fun createOrder(token: String, order: OrderCreate) = 
        api.createOrder("Bearer $token", order)
}
