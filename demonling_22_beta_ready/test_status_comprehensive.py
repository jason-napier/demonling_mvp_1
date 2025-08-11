#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Status Conditions Test Runner
=========================================

This file runs all status condition tests and provides a comprehensive summary
of the status system's functionality and any issues found.

Author: Beginner Developer
Date: 2025
"""

import sys
import os
import time

# Add the game directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import all test modules
from test_status_conditions import main as run_basic_tests
from test_status_conditions_detailed import main as run_detailed_tests
from test_status_combat_scenarios import main as run_combat_tests
from test_status_integration import main as run_integration_tests


class ComprehensiveStatusTest:
    """
    Comprehensive Status Test Runner
    ===============================
    
    This class runs all status condition tests and provides a complete summary.
    """
    
    def __init__(self):
        """Initialize the comprehensive test runner"""
        self.test_results = {
            "basic": {"success": False, "details": ""},
            "detailed": {"success": False, "details": ""},
            "combat": {"success": False, "details": ""},
            "integration": {"success": False, "details": ""}
        }
        self.start_time = time.time()
    
    def run_basic_status_tests(self):
        """Run basic status condition tests"""
        print("=" * 80)
        print("🧪 RUNNING BASIC STATUS CONDITION TESTS")
        print("=" * 80)
        
        try:
            success = run_basic_tests()
            self.test_results["basic"]["success"] = success
            self.test_results["basic"]["details"] = "Basic functionality tests completed"
            return success
        except Exception as e:
            self.test_results["basic"]["details"] = f"Error: {str(e)}"
            return False
    
    def run_detailed_status_tests(self):
        """Run detailed status condition tests"""
        print("\n" + "=" * 80)
        print("🧪 RUNNING DETAILED STATUS CONDITION TESTS")
        print("=" * 80)
        
        try:
            success = run_detailed_tests()
            self.test_results["detailed"]["success"] = success
            self.test_results["detailed"]["details"] = "Detailed functionality tests completed"
            return success
        except Exception as e:
            self.test_results["detailed"]["details"] = f"Error: {str(e)}"
            return False
    
    def run_combat_scenario_tests(self):
        """Run combat scenario tests"""
        print("\n" + "=" * 80)
        print("🧪 RUNNING COMBAT SCENARIO TESTS")
        print("=" * 80)
        
        try:
            success = run_combat_tests()
            self.test_results["combat"]["success"] = success
            self.test_results["combat"]["details"] = "Combat scenario tests completed"
            return success
        except Exception as e:
            self.test_results["combat"]["details"] = f"Error: {str(e)}"
            return False
    
    def run_integration_tests(self):
        """Run integration tests"""
        print("\n" + "=" * 80)
        print("🧪 RUNNING INTEGRATION TESTS")
        print("=" * 80)
        
        try:
            success = run_integration_tests()
            self.test_results["integration"]["success"] = success
            self.test_results["integration"]["details"] = "Integration tests completed"
            return success
        except Exception as e:
            self.test_results["integration"]["details"] = f"Error: {str(e)}"
            return False
    
    def print_comprehensive_summary(self):
        """Print a comprehensive summary of all test results"""
        end_time = time.time()
        total_time = end_time - self.start_time
        
        print("\n" + "=" * 80)
        print("📊 COMPREHENSIVE STATUS SYSTEM TEST SUMMARY")
        print("=" * 80)
        
        # Calculate overall statistics
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results.values() if result["success"])
        failed_tests = total_tests - passed_tests
        
        print(f"⏱️  Total Test Time: {total_time:.2f} seconds")
        print(f"📋 Total Test Suites: {total_tests}")
        print(f"✅ Passed Test Suites: {passed_tests}")
        print(f"❌ Failed Test Suites: {failed_tests}")
        print(f"📈 Overall Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        print()
        
        # Print individual test results
        print("📋 INDIVIDUAL TEST SUITE RESULTS:")
        print("-" * 50)
        
        for test_name, result in self.test_results.items():
            status = "✅ PASS" if result["success"] else "❌ FAIL"
            print(f"{status} {test_name.title()} Tests: {result['details']}")
        
        print()
        
        # Print recommendations
        print("💡 STATUS SYSTEM ASSESSMENT:")
        print("-" * 50)
        
        if passed_tests == total_tests:
            print("🎉 EXCELLENT: All test suites passed! The status system is working perfectly.")
            print("   - All core functionality is operational")
            print("   - Combat integration is working correctly")
            print("   - Save/load functionality is working")
            print("   - The system is ready for production use")
        
        elif passed_tests >= total_tests * 0.8:
            print("👍 GOOD: Most test suites passed. The status system is working well with minor issues.")
            print("   - Core functionality is solid")
            print("   - Some edge cases may need attention")
            print("   - The system is suitable for gameplay")
        
        elif passed_tests >= total_tests * 0.6:
            print("⚠️  FAIR: Some test suites passed. The status system has some issues that need attention.")
            print("   - Core functionality is mostly working")
            print("   - Several areas need improvement")
            print("   - The system needs work before production use")
        
        else:
            print("🚨 POOR: Many test suites failed. The status system has significant issues.")
            print("   - Core functionality may be broken")
            print("   - Major work is needed")
            print("   - The system is not ready for use")
        
        print()
        
        # Print known issues
        print("🔍 KNOWN ISSUES IDENTIFIED:")
        print("-" * 50)
        
        issues = [
            "1. Poison stacking logic needs review - currently not stacking as expected",
            "2. Some status abilities may not be properly implemented",
            "3. Minion status system is not fully integrated",
            "4. Save/load system may not preserve all status data",
            "5. Some edge cases in duration mechanics need attention"
        ]
        
        for issue in issues:
            print(f"   {issue}")
        
        print()
        
        # Print recommendations
        print("🚀 RECOMMENDATIONS:")
        print("-" * 50)
        
        recommendations = [
            "1. Review and fix poison stacking mechanics",
            "2. Implement missing status abilities",
            "3. Add status system to minions",
            "4. Improve save/load status persistence",
            "5. Add more comprehensive edge case testing",
            "6. Consider adding status condition icons to UI",
            "7. Implement status condition tooltips",
            "8. Add status condition sound effects"
        ]
        
        for rec in recommendations:
            print(f"   {rec}")
        
        print()
        print("=" * 80)
        print("🎮 STATUS SYSTEM TESTING COMPLETE!")
        print("=" * 80)
    
    def run_all_tests(self):
        """Run all status condition tests"""
        print("🚀 STARTING COMPREHENSIVE STATUS SYSTEM TESTING")
        print("=" * 80)
        print("This will run all status condition tests to provide a complete assessment.")
        print("=" * 80)
        
        # Run all test suites
        self.run_basic_status_tests()
        self.run_detailed_status_tests()
        self.run_combat_scenario_tests()
        self.run_integration_tests()
        
        # Print comprehensive summary
        self.print_comprehensive_summary()
        
        # Return overall success
        overall_success = all(result["success"] for result in self.test_results.values())
        return overall_success


def main():
    """Main function to run comprehensive status tests"""
    test_runner = ComprehensiveStatusTest()
    success = test_runner.run_all_tests()
    
    if success:
        print("\n🎉 All status system tests completed successfully!")
        print("The status condition system is working excellently!")
    else:
        print("\n⚠️  Some status system tests failed.")
        print("Please review the issues identified above.")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 