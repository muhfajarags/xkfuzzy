#!/usr/bin/env python3
"""
Example script demonstrating xkfuzzy library usage
"""

import numpy as np
import xkfuzzy

def main():
    print("=== xkfuzzy Library Demo ===\n")
    
    # Example 1: Triangular membership
    print("1. Triangular Membership Function:")
    print("   Parameters: a=0, b=5, c=10")
    values = np.array([0, 2, 5, 8, 10])
    triangular_result = xkfuzzy.calculate_membership(
        value=values, 
        membership_type="triangular", 
        a=0, b=5, c=10
    )
    for val, mem in zip(values, triangular_result):
        print(f"   Value: {val:2d}, Membership: {mem:.2f}")
    
    print("\n2. Trapezoidal Membership Function:")
    print("   Parameters: a=0, b=2, c=8, d=10")
    trapezoidal_result = xkfuzzy.calculate_membership(
        value=values, 
        membership_type="trapezoidal", 
        a=0, b=2, c=8, d=10
    )
    for val, mem in zip(values, trapezoidal_result):
        print(f"   Value: {val:2d}, Membership: {mem:.2f}")
    
    print("\n3. Gaussian Membership Function:")
    print("   Parameters: center=5, sigma=2")
    gaussian_result = xkfuzzy.calculate_membership(
        value=values, 
        membership_type="gaussian", 
        center=5, sigma=2
    )
    for val, mem in zip(values, gaussian_result):
        print(f"   Value: {val:2d}, Membership: {mem:.3f}")
    
    print("\n4. Bell-shaped Membership Function:")
    print("   Parameters: a=2, b=2, c=5")
    bell_result = xkfuzzy.calculate_membership(
        value=values, 
        membership_type="bell", 
        a=2, b=2, c=5
    )
    for val, mem in zip(values, bell_result):
        print(f"   Value: {val:2d}, Membership: {mem:.3f}")
    
    print("\n5. Single Value Example:")
    single_value = xkfuzzy.calculate_membership(
        value=3, 
        membership_type="triangular", 
        a=0, b=5, c=10
    )
    print(f"   Membership for value 3: {single_value:.2f}")
    
    print("\n=== Demo Complete ===")

if __name__ == "__main__":
    main()
