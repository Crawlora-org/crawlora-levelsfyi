use crawlora_levelsfyi::{
    Client, LevelsfyiCompanySearchParams, ModelLevelsfyiCompanySearchResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .levelsfyi
        .company_search(LevelsfyiCompanySearchParams {
            query: Some("Google".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelLevelsfyiCompanySearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
