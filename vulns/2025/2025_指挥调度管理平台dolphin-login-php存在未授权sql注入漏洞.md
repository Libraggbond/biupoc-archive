---
title: 指挥调度管理平台dolphin_login.php存在未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 指挥调度管理平台
published: '2025-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TjNcftBU3V0mrFmLwB1KXfzkBcOAqJdokjaVU46Rsa44GJSDP1z0GBBqdnvat5Ryu-Ie_LZ896A_GFf7B0YxNbaaBNJr6QbsTpSIDene2cMjG-fn3HrMf8-5BISXadynEAg
references:
- https://ddpoc.com/DVB-2025-9084.html
- https://www.ddpoc.com/DVB-2026-10777.html
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 指挥调度管理平台dolphin_login.php存在未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TjNcftBU3V0mrFmLwB1KXfzkBcOAqJdokjaVU46Rsa44GJSDP1z0GBBqdnvat5Ryu-Ie_LZ896A_GFf7B0YxNbaaBNJr6QbsTpSIDene2cMjG-fn3HrMf8-5BISXadynEAg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：指挥调度管理平台
- **收录日期**：2025-04-16
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台的 dolphin_login.php文件存在 SQL 注入漏洞，攻击者可通过构造恶意请求参数（如 GET/POST 数据）注入非法 SQL代码，从而绕过身份验证、窃取数据库敏感信息或执行任意数据库操作。该漏洞源于代码层未对用户输入进行严格的参数化过滤或预编译处理，存在较高的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9084.html
- https://www.ddpoc.com/DVB-2026-10777.html
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
