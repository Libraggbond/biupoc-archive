---
title: 智联云采 SRM2.0 /a/sys/sysMessage/statusList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智联云采
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bXVWAOCabtqiYFHSnsqQR7gN8qTwpiNnsG8IeCcxxfBsx3rWxak1BUYt4DKjP4sEgqw0kic2IX-o3uzYq0g52Tzf7oDJJXAb58FaVJGcsZaNDI7mLKiIuyg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8481.html
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/IDHALASHAO/article/details/143981004
- https://www.wlaqsys.com/archives/13151
- https://blog.csdn.net/user_hs/article/details/143063377
---

# 智联云采 SRM2.0 /a/sys/sysMessage/statusList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bXVWAOCabtqiYFHSnsqQR7gN8qTwpiNnsG8IeCcxxfBsx3rWxak1BUYt4DKjP4sEgqw0kic2IX-o3uzYq0g52Tzf7oDJJXAb58FaVJGcsZaNDI7mLKiIuyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智联云采
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

智联云采 SRM2.0是智联云采推出的一款企业级供应链管理（SRM）系统，为企业提供供应商管理、采购管理、合同管理、订单管理、对账管理、财务协同等综合解决方案。该系统采用 Java 技术架构，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造业、能源、化工、交通等国民经济重点行业。智联云采 SRM2.0 /a/sys/sysMessage/statusList 接口存在 SQL 注入漏洞，攻击者可通过 delStatus 参数进行报错注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8481.html
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/IDHALASHAO/article/details/143981004
- https://www.wlaqsys.com/archives/13151
- https://blog.csdn.net/user_hs/article/details/143063377
