---
title: 致翔OA open_juese.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 致翔OA
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OIr4jboQ5rX8bgB0R0WGnqblhz3SEnfqpIsmDMqxrtTi__XxI-64HR_jNiipoMSZxdvq4whcT9qEJyGhJLzinNvhZA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E7%BF%94OA/%E8%87%B4%E7%BF%94OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3open_juese%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859890787385131010
- https://blog.csdn.net/2303_77176437/article/details/143507627
- https://ddpoc.com/DVB-2024-8502.html
- https://cn-sec.com/archives/3438374.html
- https://cn-sec.com/archives/3465715.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E7%BF%94OA-msglog.aspx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 致翔OA open_juese.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OIr4jboQ5rX8bgB0R0WGnqblhz3SEnfqpIsmDMqxrtTi__XxI-64HR_jNiipoMSZxdvq4whcT9qEJyGhJLzinNvhZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：致翔OA
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%87%B4%E7%BF%94OA/%E8%87%B4%E7%BF%94OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3open_juese%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859890787385131010
- https://blog.csdn.net/2303_77176437/article/details/143507627
- https://ddpoc.com/DVB-2024-8502.html
- https://cn-sec.com/archives/3438374.html
- https://cn-sec.com/archives/3465715.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E8%87%B4%E7%BF%94OA-msglog.aspx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
