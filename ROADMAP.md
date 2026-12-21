# Roadmap
 
## Current state (v0.1)
Spam/ham classifier: TF-IDF + Multinomial Naive Bayes, command line only, small synthetic English dataset. Its scores do not reflect real-world accuracy.
 
## v0.2: Data and model quality
- [ ] Train on larger public data (SpamAssassin, Enron-Spam) plus your own labelled mail
- [ ] Remove duplicates; split train/test by time
- [ ] Use stratified cross-validation; tune `alpha` and n-grams
- [ ] Track spam precision, recall and false-positive rate
- [ ] Add sender, domain, link and attachment features
- [ ] Compare with Complement Naive Bayes, logistic regression and linear SVM
- [ ] Add Vietnamese and other multilingual support
 
## v0.3: Service
- [ ] FastAPI endpoints: `POST /classify`, `POST /feedback`, `GET /health`
- [ ] Dockerfile, CI tests, model versioning
 
## How to deploy in a real scenario (applying to email)
 
### 1. Choose an integration
 
| Mailbox | Method |
|---|---|
| Any IMAP server | Poll with `imaplib`, move spam to a folder |
| Gmail / Google Workspace | Gmail API with push notifications through Pub/Sub, apply labels |
| Outlook / Microsoft 365 | Microsoft Graph change notifications, move messages |
| Own mail server | Milter or content filter for Postfix |
 
### 2. Flow
new email → parse MIME → classify → apply threshold → label or move → log → user feedback → retrain
 
### 3. Decision thresholds (starting points, tune on validation data)
- Spam probability ≥ 0.90: move to Spam
- 0.60 to 0.90: label "Suspicious"
- Below 0.60: leave in Inbox
- Never delete automatically
 
### 4. Rollout
1. Shadow mode: predict and log only, for 2 to 4 weeks
2. Label only, for a pilot group
3. Move to Spam, with an easy undo
 
### 5. Security and privacy
- Use OAuth 2.0 with the narrowest scopes; keep secrets out of the repository
- Get user consent; do not log email bodies; encrypt stored data
- Never open links or attachments during classification
- Load only model files you created (`joblib` files can run code)
- Keep the provider's spam and malware filtering enabled
 
### 6. Operations
- Run as a Docker container or system service with a queue and retries
- Track processed message IDs to avoid handling mail twice
- Monitor latency, errors, spam ratio and user corrections
- Retrain on a schedule; release only if metrics improve; keep a rollback version
 
## Later
- [ ] More categories (work, promotions, social, phishing)
- [ ] Web dashboard for review and feedback
- [ ] Transformer model for difficult cases
 