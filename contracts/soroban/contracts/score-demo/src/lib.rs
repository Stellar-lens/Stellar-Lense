#![no_std]
use soroban_sdk::{contract, contractimpl, Address, Env};

#[contract]
pub struct ScoreDemo;

#[contractimpl]
impl ScoreDemo {
    /// One synthetic example per publisher. A score is a self-reported claim.
    pub fn publish(env: Env, publisher: Address, score: u32) {
        publisher.require_auth();
        assert!(score <= 100, "invalid score");
        assert!(!env.storage().persistent().has(&publisher), "already published");
        env.storage().persistent().set(&publisher, &score);
    }

    pub fn read(env: Env, publisher: Address) -> Option<u32> {
        env.storage().persistent().get(&publisher)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use soroban_sdk::testutils::Address as _;

    #[test]
    fn separates_publishers_and_missing_values() {
        let env = Env::default();
        let id = env.register_contract(None, ScoreDemo);
        let client = ScoreDemoClient::new(&env, &id);
        let publisher = Address::generate(&env);
        assert!(client.try_publish(&publisher, &56).is_err());
        env.mock_all_auths();
        assert!(client.try_publish(&publisher, &101).is_err());
        client.publish(&publisher, &56);
        assert!(client.try_publish(&publisher, &0).is_err());
        assert_eq!(client.read(&publisher), Some(56));
        assert_eq!(client.read(&Address::generate(&env)), None);
    }
}
