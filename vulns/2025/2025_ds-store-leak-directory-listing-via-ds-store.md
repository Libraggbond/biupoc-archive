---
title: 'ds-store-leak: Directory Listing via DS_Store'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ds-store-leak
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/ds-store-leak.yaml
biupoc_url: https://poc.biu.life/ti/Nt0U8gZRoPVL9VU1Zk_wH2GavMeko8AAAtjnrqlix9py1r7DPhbT5CT4DAASf2WpTSHNFgFwGpSkagpH7elKYxY
references:
- https://github.com/lijiejie/ds_store_exp
- https://github.com/jionin-real/DsSScan
- https://github.com/Keramas/DS_Walk
- https://rolandhack6.medium.com/sensitive-information-leak-via-forgotten-ds-store-file-on-redacted-com-b9756f3b1142
- https://maordayanofficial.medium.com/ds-store-hunting-uncovering-sensitive-data-in-bug-bounty-programs-fc3f925c9c52
- https://www.webasha.com/blog/ds_store-vulnerabilities-a-guide-to-understanding-and-prevention
- https://en.wikipedia.org/wiki/.DS_Store
- https://cyberant.com/en/the-risk-of-ds_store/
- https://www.tenable.com/plugins/nessus/10756
- https://www.intego.com/mac-security-blog/possible-security-issue-involving-ds_store-files-on-web-servers/
- https://cybernews.com/security/microsoft-vancouver-leaking-website-credentials-via-overlooked-ds-store-file/
- https://omespino.com/write-up-file-disclosure-via-ds_store-file-macos/
---

# ds-store-leak: Directory Listing via DS_Store

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nt0U8gZRoPVL9VU1Zk_wH2GavMeko8AAAtjnrqlix9py1r7DPhbT5CT4DAASf2WpTSHNFgFwGpSkagpH7elKYxY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ds-store-leak
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Directory listing via DS_Store file.

## PoC

```yaml
id: ds-store-leak

info:
  name: Directory Listing via DS_Store
  author: 0w4ys
  severity: info
  verified: true
  description: |-
    Directory listing via DS_Store file.
  tags: ds-store,leak

rules:
  r0:
    request:
      method: GET
      path: /.DS_Store
    expression: response.status == 200 && response.body.bcontains(b'Bud1')
expression: r0()
```

独立文件：[`pocs/2025/2025_ds-store-leak-directory-listing-via-ds-store.yaml`](../../pocs/2025/2025_ds-store-leak-directory-listing-via-ds-store.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/ds-store-leak.yaml
- https://github.com/lijiejie/ds_store_exp
- https://github.com/jionin-real/DsSScan
- https://github.com/Keramas/DS_Walk
- https://rolandhack6.medium.com/sensitive-information-leak-via-forgotten-ds-store-file-on-redacted-com-b9756f3b1142
- https://maordayanofficial.medium.com/ds-store-hunting-uncovering-sensitive-data-in-bug-bounty-programs-fc3f925c9c52
- https://www.webasha.com/blog/ds_store-vulnerabilities-a-guide-to-understanding-and-prevention
- https://en.wikipedia.org/wiki/.DS_Store
- https://cyberant.com/en/the-risk-of-ds_store/
- https://www.tenable.com/plugins/nessus/10756
- https://www.intego.com/mac-security-blog/possible-security-issue-involving-ds_store-files-on-web-servers/
- https://cybernews.com/security/microsoft-vancouver-leaking-website-credentials-via-overlooked-ds-store-file/
- https://omespino.com/write-up-file-disclosure-via-ds_store-file-macos/
