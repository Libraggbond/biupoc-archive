---
title: 时空智友企业流程化管控系统indexService.notice存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 时空智友
product: 时空智友企业流程化管控系统
published: '2025-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4vQWrJFvfNLW7FioumMvkgnShaKvpuWdVpX4BGkgmFJXmza9Zeh78cw5W4QuhttNBd6Kz7JpKSh1nCVHYp6N_rJ1ifmtqBdxkKJNw_M97tHupsE4uxzU5x0SFBR4-FrqF--RiV56wHdFQA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
- https://wiki.shikangsi.com/profile/1447/
---

# 时空智友企业流程化管控系统indexService.notice存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4vQWrJFvfNLW7FioumMvkgnShaKvpuWdVpX4BGkgmFJXmza9Zeh78cw5W4QuhttNBd6Kz7JpKSh1nCVHYp6N_rJ1ifmtqBdxkKJNw_M97tHupsE4uxzU5x0SFBR4-FrqF--RiV56wHdFQA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：时空智友企业流程化管控系统
- **收录日期**：2025-04-28
- **PoC 状态**：Not yet public

## 描述

时空智友企业流程化管控系统存在SQL注入漏洞，攻击者通过恶意构造的SQL查询来执行未经授权的数据库操作。当应用程序未能正确验证、转义或过滤用户提供的输入数据时，攻击者可以利用这个漏洞来执行恶意的SQL语句，从而绕过应用程序的访问控制和执行非法操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
- https://wiki.shikangsi.com/profile/1447/
