---
title: 帆软报表 /WebReport/ReportServe?op=plugin_logdb 代码执行漏洞
cve: ''
severity: 高危
type: 代码执行,两高一弱2025
vendor: 帆软
product: 帆软报表
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zmuVJ-0K8b9ZZCZGe8nM0Jm1CEdwXp5iZd4ZBqRz2SvOCiIQFZQyPTFVXvKKbkxlQ1tPw19SKGFKtUKiEY4pX6kYc8QBDKf-7XQm_AnkWAD-vov_jwSNcv4XmS4
references:
- https://avd.aliyun.com/detail?id=AVD-2022-1418772
- https://www.secevery.com/toBugInfo?id=1866428868099620866
- https://zone.ci/aliyun/ali_highrisk/11444.html
---

# 帆软报表 /WebReport/ReportServe?op=plugin_logdb 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zmuVJ-0K8b9ZZCZGe8nM0Jm1CEdwXp5iZd4ZBqRz2SvOCiIQFZQyPTFVXvKKbkxlQ1tPw19SKGFKtUKiEY4pX6kYc8QBDKf-7XQm_AnkWAD-vov_jwSNcv4XmS4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行,两高一弱2025
- **影响产品**：帆软报表
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

帆软报表 /WebReport/ReportServer?op=plugin_logdb 接口存在 JDBC 导致的代码执行漏洞。该漏洞源于帆软报表系统在处理 LogDB 日志数据库的 JDBC 数据连接时，未对用户输入进行充分验证，攻击者可以通过构造特定的请求（如包含恶意的 SQL 语句或 JDBC 参数）触发远程代码执行（RCE）。具体而言，未经授权的攻击者可利用 SQLite 数据库的特性，通过 /view/ReportServer 接口中的参数（如 test 和 n）注入恶意代码，从而写入 Webshell 或执行任意系统命令。该漏洞主要影响使用 SQLite 作为日志数据库的帆软报表版本，尤其是未及时更新的 FineReport 8.0、9.0、10.* 和 11.* 系列。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-1418772
- https://www.secevery.com/toBugInfo?id=1866428868099620866
- https://zone.ci/aliyun/ali_highrisk/11444.html
