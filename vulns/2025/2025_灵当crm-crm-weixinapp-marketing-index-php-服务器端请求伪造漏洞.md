---
title: 灵当CRM /crm/WeiXinApp/marketing/index.php 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: HW-2025,服务器端请求伪造
vendor: 灵当
product: 灵当CRM
published: '2025-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NRN0gR1u4mcSZWWoM_taPumcByG5Z0lboermxnLtQVXK8M4q8Q0b_y2cZPKi0hJLcsAu_5vxU5Qd88Ruzk2WsAskCxeyFI7bufYyCjGq3rlpJdoI2e8Bb3uU3tdRcyFWwbWoNdyg
references:
- https://nosec.org/m/share/5903.html
- https://cn-sec.com/archives/3192400.html
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://github.com/hackoadmin/POC2/blob/main/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3368889.html
- https://blog.csdn.net/m0_66808441/article/details/146780534
---

# 灵当CRM /crm/WeiXinApp/marketing/index.php 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NRN0gR1u4mcSZWWoM_taPumcByG5Z0lboermxnLtQVXK8M4q8Q0b_y2cZPKi0hJLcsAu_5vxU5Qd88Ruzk2WsAskCxeyFI7bufYyCjGq3rlpJdoI2e8Bb3uU3tdRcyFWwbWoNdyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,服务器端请求伪造
- **影响产品**：灵当CRM
- **收录日期**：2025-07-23
- **PoC 状态**：Not yet public

## 描述

灵当CRM的copyLinkToContent功能存在SSRF（服务器端请求伪造）漏洞，攻击者可以通过构造恶意请求，利用受害服务器向任意目标发送请求，可能导致敏感信息泄露或进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5903.html
- https://cn-sec.com/archives/3192400.html
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://github.com/hackoadmin/POC2/blob/main/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3368889.html
- https://blog.csdn.net/m0_66808441/article/details/146780534
