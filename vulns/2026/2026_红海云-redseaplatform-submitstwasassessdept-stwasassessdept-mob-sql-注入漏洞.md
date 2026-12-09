---
title: 红海云 /RedseaPlatform/submitStWasAssessDept/StWasAssessDept.mob SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 红海云
product: 红海云
published: '2026-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/usl-hgpKYWoea84sLMSMcVqADjGBlqIoPLtBJZul8DSAX_J0oJGZa2NgPQ6fzIck7yH1j3jV1H0bWFYlJp_x1k5vCVvSiWC1SrkdHua2XA1CG4W4VF-Q0i9zcinGKDcnsQ
references:
- https://mrxn.net/jswz/redseaplatform-submitStWasAssessDept-StWasAssessDept-sqli.html
- https://www.ddpoc.com/DVB-2025-10335.html
- https://cn-sec.com/archives/4874652.html
- https://ddpoc.com/DVB-2024-7662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR%E7%B3%BB%E7%BB%9Fpc.mob%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/3
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/stwasassessdept
---

# 红海云 /RedseaPlatform/submitStWasAssessDept/StWasAssessDept.mob SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/usl-hgpKYWoea84sLMSMcVqADjGBlqIoPLtBJZul8DSAX_J0oJGZa2NgPQ6fzIck7yH1j3jV1H0bWFYlJp_x1k5vCVvSiWC1SrkdHua2XA1CG4W4VF-Q0i9zcinGKDcnsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：红海云
- **收录日期**：2026-02-06
- **PoC 状态**：Not yet public

## 描述

红海云 HR 系统/RedseaPlatform/submitStWasAssessDept/StWasAssessDept.mob接口存在 SQL 注入漏洞。该接口未对用户输入的参数进行有效过滤和转义，攻击者可构造恶意 SQL 语句注入到数据库查询中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/redseaplatform-submitStWasAssessDept-StWasAssessDept-sqli.html
- https://www.ddpoc.com/DVB-2025-10335.html
- https://cn-sec.com/archives/4874652.html
- https://ddpoc.com/DVB-2024-7662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR%E7%B3%BB%E7%BB%9Fpc.mob%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/3
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/tag/stwasassessdept
