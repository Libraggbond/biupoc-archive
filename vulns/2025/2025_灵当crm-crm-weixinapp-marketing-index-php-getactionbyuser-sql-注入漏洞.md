---
title: 灵当CRM /crm/WeiXinApp/marketing/index.php getActionByUser SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 灵当
product: 灵当CRM
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KsZpKd28-DUd__P6CpA_ODJ1xzIBq_MLHZPXOMRkmslP49XY0ybWTdYHMudrxzRKpQKpBmwqvdwtjxpw80MtPrsAAEAGMkr4xvwrae2310lTLm-YFIRcNQ-fY0k7YgRsA6YVIiQWR6Y
references:
- https://github.com/hackoadmin/POC2/blob/main/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://cn-sec.com/archives/3192400.html
- https://cn-sec.com/archives/3184395.html
- https://vuldb.com/vuln/283969
- https://blog.csdn.net/weixin_65311462/article/details/142532387
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getMyAmbassador%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3655744.html
- https://blog.csdn.net/m0_66808441/article/details/146780534
---

# 灵当CRM /crm/WeiXinApp/marketing/index.php getActionByUser SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KsZpKd28-DUd__P6CpA_ODJ1xzIBq_MLHZPXOMRkmslP49XY0ybWTdYHMudrxzRKpQKpBmwqvdwtjxpw80MtPrsAAEAGMkr4xvwrae2310lTLm-YFIRcNQ-fY0k7YgRsA6YVIiQWR6Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：灵当CRM
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

灵当CRM标准版是国内最受欢迎的CRM软件，适用于以销售和服务业务为主的中小型企业。该漏洞存在于灵当CRM /crm/WeiXinApp/marketing/index.php接口中的getActionByUser方法，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取服务器的敏感信息，可能导致数据泄露和系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://cn-sec.com/archives/3192400.html
- https://cn-sec.com/archives/3184395.html
- https://vuldb.com/vuln/283969
- https://blog.csdn.net/weixin_65311462/article/details/142532387
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getMyAmbassador%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3655744.html
- https://blog.csdn.net/m0_66808441/article/details/146780534
