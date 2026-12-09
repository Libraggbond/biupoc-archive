---
title: 章管家 /listUploadIntelligent.htm SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 章管家
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oo45Zv2o5Cggwuj60cRhu19BUjnhGF42iSe1s4xOCr9935_h3rA9oA3FCOIesJtg8zQFBC106T7D9NFARN3EBM0saOIt76LLNhf4jEH1bi4
references: []
---

# 章管家 /listUploadIntelligent.htm SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oo45Zv2o5Cggwuj60cRhu19BUjnhGF42iSe1s4xOCr9935_h3rA9oA3FCOIesJtg8zQFBC106T7D9NFARN3EBM0saOIt76LLNhf4jEH1bi4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：章管家
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

章管家是一款集智能印章管理系统、APP、智能终端设备于一体的印章智慧管理解决方案，由上海建业信息科技股份有限公司推出。该产品旨在通过智能化手段，解决企业实体印章使用与管理的难点与痛点，提升印章管理的安全性和效率，为企业印章管理提供了强有力的支持。章管家 listUploadIntelligent.htm&nbsp;接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
