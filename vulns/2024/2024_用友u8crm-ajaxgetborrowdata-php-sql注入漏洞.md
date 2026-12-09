---
title: 用友U8CRM ajaxgetborrowdata.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oxSp2KT2TXnC53mYfrN914pcYWjz7cWXxju4LNWkQxr0Wk0Z2vxlSJspoGoNu14yWe5rfjSxsqsdDj1H8jigkJZ28XDaBwbdEkY
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://www.secevery.com/toBugInfo?id=1861362985446719489
- https://ddpoc.com/DVB-2024-8509.html
- https://cn-sec.com/archives/3491696.html
- https://cn-sec.com/archives/3495762.html
- https://cn-sec.com/archives/3492087.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/707.html
- https://cn-sec.com/archives/3932595.html
---

# 用友U8CRM ajaxgetborrowdata.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oxSp2KT2TXnC53mYfrN914pcYWjz7cWXxju4LNWkQxr0Wk0Z2vxlSJspoGoNu14yWe5rfjSxsqsdDj1H8jigkJZ28XDaBwbdEkY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-11-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://www.secevery.com/toBugInfo?id=1861362985446719489
- https://ddpoc.com/DVB-2024-8509.html
- https://cn-sec.com/archives/3491696.html
- https://cn-sec.com/archives/3495762.html
- https://cn-sec.com/archives/3492087.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/707.html
- https://cn-sec.com/archives/3932595.html
