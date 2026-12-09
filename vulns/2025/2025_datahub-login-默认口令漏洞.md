---
title: DataHub /logIn 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: DataHub
published: '2025-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8GJwg1JDqn5I5j94F9vqq6tUr78UGcF72N-ybem1TJG8v-S7eIlLsZOQHSn1PiD9g3vzrJRdj0Z_K5P-
references:
- https://docs.datahub.com/docs/authentication/changing-default-credentials
- https://github.com/datahub-project/datahub/security/advisories/GHSA-mcrw-j7x9-x556
- https://github.com/datahub-project/datahub/issues/1620
- https://github.blog/security/vulnerability-research/github-security-lab-audited-datahub-heres-what-they-found/
- https://docs.datahub.com/docs/authentication
- https://github.com/datahub-project/datahub/blob/master/datahub-frontend/conf/user.props
- https://securitylab.github.com/advisories/GHSL-2022-076_GHSL-2022-083_DataHub/
- http://www.yxfzedu.com/article/3985
---

# DataHub /logIn 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8GJwg1JDqn5I5j94F9vqq6tUr78UGcF72N-ybem1TJG8v-S7eIlLsZOQHSn1PiD9g3vzrJRdj0Z_K5P-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：DataHub
- **收录日期**：2025-10-10
- **PoC 状态**：Not yet public

## 描述

DataHub 是领先的开源数据目录，可帮助团队发现、了解和管理其数据资产。其存在默认管理账户admin/admin。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.datahub.com/docs/authentication/changing-default-credentials
- https://github.com/datahub-project/datahub/security/advisories/GHSA-mcrw-j7x9-x556
- https://github.com/datahub-project/datahub/issues/1620
- https://github.blog/security/vulnerability-research/github-security-lab-audited-datahub-heres-what-they-found/
- https://docs.datahub.com/docs/authentication
- https://github.com/datahub-project/datahub/blob/master/datahub-frontend/conf/user.props
- https://securitylab.github.com/advisories/GHSL-2022-076_GHSL-2022-083_DataHub/
- http://www.yxfzedu.com/article/3985
