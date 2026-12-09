---
title: 红海eHR StWasAssessDept SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 红海云
product: 红海云eHR
published: '2025-07-11 16:46:39'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qnelGFdE330rJ11R41tzK3wPPUsrGU2ghrQzre_a524o5JTNhmjs8_1rnXOCnOuJH3wZlFYhvqGtJBLe41m2XU98G2s
references:
- https://www.ddpoc.com/DVB-2025-10335.html
- https://mrxn.net/jswz/redseaplatform-submitStWasAssessDept-StWasAssessDept-sqli.html
- https://starmap.dbappsecurity.com.cn/info/6972
- https://ddpoc.com/DVB-2024-7662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR%E7%B3%BB%E7%BB%9Fpc.mob%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1825823508572315650
---

# 红海eHR StWasAssessDept SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qnelGFdE330rJ11R41tzK3wPPUsrGU2ghrQzre_a524o5JTNhmjs8_1rnXOCnOuJH3wZlFYhvqGtJBLe41m2XU98G2s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：红海云eHR
- **收录日期**：2025-07-11 16:46:39
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10335.html
- https://mrxn.net/jswz/redseaplatform-submitStWasAssessDept-StWasAssessDept-sqli.html
- https://starmap.dbappsecurity.com.cn/info/6972
- https://ddpoc.com/DVB-2024-7662.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR/%E7%BA%A2%E6%B5%B7%E4%BA%91eHR%E7%B3%BB%E7%BB%9Fpc.mob%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1825823508572315650
