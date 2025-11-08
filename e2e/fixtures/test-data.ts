/**
 * Test Data Generators for E2E Tests
 *
 * Provides consistent test data across E2E test scenarios
 */

import { faker } from '@faker-js/faker'

export interface TestUser {
  email: string
  password: string
  fullName: string
}

export interface TestDocument {
  title: string
  category: string
  description: string
  filePath: string
}

export interface TestTask {
  title: string
  description: string
  priority: string
  dueDate: string
}

export interface TestExpense {
  amount: number
  category: string
  merchant: string
  description: string
  date: string
}

/**
 * Generate test user credentials
 */
export function generateTestUser(): TestUser {
  return {
    email: faker.internet.email().toLowerCase(),
    password: 'TestPassword123!',
    fullName: faker.person.fullName(),
  }
}

/**
 * Predefined test user for consistent testing
 */
export const defaultTestUser: TestUser = {
  email: 'test@homefy.com',
  password: 'TestPassword123!',
  fullName: 'Test User',
}

/**
 * Generate test document data
 */
export function generateTestDocument(): TestDocument {
  return {
    title: `${faker.company.name()} Receipt`,
    category: faker.helpers.arrayElement(['receipt', 'bill', 'medical', 'tax']),
    description: faker.lorem.sentence(),
    filePath: './fixtures/test-documents/sample-receipt.pdf',
  }
}

/**
 * Generate test task data
 */
export function generateTestTask(): TestTask {
  return {
    title: faker.lorem.words(3),
    description: faker.lorem.sentence(),
    priority: faker.helpers.arrayElement(['low', 'medium', 'high', 'urgent']),
    dueDate: faker.date.future().toISOString(),
  }
}

/**
 * Generate test expense data
 */
export function generateTestExpense(): TestExpense {
  return {
    amount: parseFloat(faker.finance.amount(10, 500, 2)),
    category: faker.helpers.arrayElement([
      'groceries',
      'dining',
      'utilities',
      'transportation',
      'healthcare',
    ]),
    merchant: faker.company.name(),
    description: faker.lorem.sentence(),
    date: faker.date.recent().toISOString(),
  }
}

/**
 * Sample documents for upload testing
 */
export const sampleDocuments = {
  receipt: './fixtures/test-documents/sample-receipt.pdf',
  bill: './fixtures/test-documents/sample-bill.pdf',
  medical: './fixtures/test-documents/sample-medical.pdf',
  tax: './fixtures/test-documents/sample-tax.pdf',
  image: './fixtures/test-documents/sample-image.jpg',
}

/**
 * Test data scenarios for specific flows
 */
export const testScenarios = {
  newUser: {
    email: 'newuser@homefy.com',
    password: 'SecurePassword123!',
    fullName: 'Sarah Johnson',
  },

  groceryExpense: {
    amount: 125.50,
    category: 'groceries',
    merchant: 'Whole Foods',
    description: 'Weekly grocery shopping',
    date: new Date().toISOString(),
  },

  urgentTask: {
    title: 'Schedule doctor appointment',
    description: 'Call to schedule annual checkup',
    priority: 'urgent',
    dueDate: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString(), // Tomorrow
  },
}
