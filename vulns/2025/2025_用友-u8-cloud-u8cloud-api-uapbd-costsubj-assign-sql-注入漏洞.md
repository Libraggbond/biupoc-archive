---
title: 用友-U8-Cloud /u8cloud/api/uapbd.costsubj.assign SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 用友
product: 用友U8 Cloud
published: '2025-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2AkMwW4hCSpMCnVCG_HFuKgqwLv4JrHvnDLm5o49IUBl5kEC3fYMih_r07926bmN0xOZyDElrRRD4UdJ5ilaa4wMNrNM9K7oLsVaudQZEwNc-xZ-2tm92rle
references:
- https://www.ddpoc.com/DVB-2025-9775.html
- https://nosec.org/m/share/5906.html
- https://www.xtcaq.com/nd.jsp?id=9442
- https://cn-sec.com/archives/4298672.html
- https://www.mhtsec.com/807/
---

# 用友-U8-Cloud /u8cloud/api/uapbd.costsubj.assign SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2AkMwW4hCSpMCnVCG_HFuKgqwLv4JrHvnDLm5o49IUBl5kEC3fYMih_r07926bmN0xOZyDElrRRD4UdJ5ilaa4wMNrNM9K7oLsVaudQZEwNc-xZ-2tm92rle) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-07-26
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业管理软件，广泛应用于企业的财务、人力资源和供应链管理等领域。该漏洞存在于/u8cloud/api/uapbd.costsubj.assign接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞进行SQL注入攻击，从而获取数据库中的敏感信息或对数据库进行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9775.html
- https://nosec.org/m/share/5906.html
- https://www.xtcaq.com/nd.jsp?id=9442
- https://cn-sec.com/archives/4298672.html
- https://www.mhtsec.com/807/
