---
title: 云时空社会化商业ERP系统 /slogin/service SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 云时空
published: '2025-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/no_8vB3WLRGuINfbn5BfiXEwJL5CJl0QF1elRWLmWD9M1_RrxUTCR6rvwrEm69ywrDBULi4TNlJIkXqnLiXHh1ZpWtcp_8gaCrNkemHl9TGE87NhAj6shHrO3Ic
references:
- https://blog.csdn.net/u010025272/article/details/138010495
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E4%BA%91%E6%97%B6%E7%A9%BA%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9FvalidateLoginName%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/webapp/%E4%BA%91%E6%97%B6%E7%A9%BA-%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9F-validateLoginName-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/2396.html
- https://www.ddpoc.com/DVB-2021-2745.html
- https://www.ddpoc.com/DVB-2023-5354.html
- https://github.com/adminlove520/vulnerability/blob/main/Y24-7%E4%BA%91%E6%97%B6%E7%A9%BA-%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9F-SQL.pdf
---

# 云时空社会化商业ERP系统 /slogin/service SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/no_8vB3WLRGuINfbn5BfiXEwJL5CJl0QF1elRWLmWD9M1_RrxUTCR6rvwrEm69ywrDBULi4TNlJIkXqnLiXHh1ZpWtcp_8gaCrNkemHl9TGE87NhAj6shHrO3Ic) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：云时空
- **收录日期**：2025-01-23
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/u010025272/article/details/138010495
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E4%BA%91%E6%97%B6%E7%A9%BA%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9FvalidateLoginName%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/webapp/%E4%BA%91%E6%97%B6%E7%A9%BA-%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9F-validateLoginName-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/2396.html
- https://www.ddpoc.com/DVB-2021-2745.html
- https://www.ddpoc.com/DVB-2023-5354.html
- https://github.com/adminlove520/vulnerability/blob/main/Y24-7%E4%BA%91%E6%97%B6%E7%A9%BA-%E7%A4%BE%E4%BC%9A%E5%8C%96%E5%95%86%E4%B8%9AERP%E7%B3%BB%E7%BB%9F-SQL.pdf
