---
title: 索贝 template/api/styleList/3 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: 索贝
product: 索贝template/api/styleList/3
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HCE6nyLUnp-YVBBef-NofkqT8BdGt6M98gS1HKoFB5QGkFG8UiMRoGg_LwmOnO-Ed4SzHBC_ZS7BuWfbfVMrPsmXQC3LuQVXUnnWWaP2lLU
references:
- https://nosec.org/m/share/5905.html
- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://www.ddpoc.com/DVB-2025-9632.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93%E5%AD%98%E5%9C%A8%E7%A1%AC%E7%BC%96%E7%A0%81%E6%BC%8F%E6%B4%9E.md
---

# 索贝 template/api/styleList/3 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HCE6nyLUnp-YVBBef-NofkqT8BdGt6M98gS1HKoFB5QGkFG8UiMRoGg_LwmOnO-Ed4SzHBC_ZS7BuWfbfVMrPsmXQC3LuQVXUnnWWaP2lLU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：索贝template/api/styleList/3
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

索贝是一个网站内容管理系统，提供模板管理和配置功能。系统在template/api/styleList/3接口处未实施有效的身份验证机制，导致攻击者无需登录认证即可直接访问该接口。攻击者通过发送特定请求，能够获取到系统内部样式列表等敏感配置信息，这些信息可能为后续攻击提供便利，例如暴露系统内部结构或配置细节，建议管理员及时检查并加固该接口的访问控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5905.html
- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://www.ddpoc.com/DVB-2025-9632.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93%E5%AD%98%E5%9C%A8%E7%A1%AC%E7%BC%96%E7%A0%81%E6%BC%8F%E6%B4%9E.md
