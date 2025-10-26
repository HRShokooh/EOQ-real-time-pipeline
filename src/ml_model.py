import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

class InventoryPredictor:
    def __init__(self, random_state=42):
        self.model = RandomForestRegressor(random_state=random_state)
        self.scaler = StandardScaler()
        
    def prepare_features(self, orders_df):
        """Prepare features for ML model"""
        features = pd.DataFrame({
            'month': orders_df['month'],
            'quarter': orders_df['quarter'],
            'dayofweek': orders_df['dayofweek'],
            'previous_quantity': orders_df.groupby('productid')['quantity'].shift(1),
            'avg_quantity_3m': orders_df.groupby('productid')['quantity'].rolling(window=3).mean().values,
            'order_value': orders_df['ordervalue']
        })
        
        # Fill NaN values
        features = features.fillna(method='bfill')
        return features
    
    def train(self, orders_df):
        """Train the model"""
        X = self.prepare_features(orders_df)
        y = orders_df['quantity']
        
        # Split the data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        
        # Calculate and print accuracy metrics
        X_test_scaled = self.scaler.transform(X_test)
        score = self.model.score(X_test_scaled, y_test)
        print(f"Model R² score: {score:.4f}")
        
        return self.model
    
    def predict(self, features):
        """Make predictions"""
        features_scaled = self.scaler.transform(features)
        return self.model.predict(features_scaled)
    
    def get_feature_importance(self):
        """Get feature importance scores"""
        if hasattr(self, 'model'):
            feature_importance = pd.DataFrame({
                'feature': ['month', 'quarter', 'dayofweek', 'previous_quantity', 'avg_quantity_3m', 'order_value'],
                'importance': self.model.feature_importances_
            })
            return feature_importance.sort_values('importance', ascending=False)
        else:
            raise ValueError("Model has not been trained yet")