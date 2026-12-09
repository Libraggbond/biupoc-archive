---
title: 赛普EAP企业适配管理平台FillData.ashx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 赛普EAP企业适配管理平台
published: '2025-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7nsgBDZ6UVSSuyv1-19hqBQgOqd1kKpCkfUZNoF6gLhj3nKkE5E0wWcyb_rqIquQJqkYP7P8cnyHLtKJqdj8Fuv3zl4EChhJIZXoKonwAtP2clyMuqLrKBhBMqaWVQ
references:
- https://www.ddpoc.com/DVB-2025-10544.html
- https://ddpoc.com/DVB-2025-10482.html
- https://www.gm7.org/archives/41059
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E6%99%AE/%E8%B5%9B%E6%99%AEEAP%E4%BC%81%E4%B8%9A%E9%80%82%E9%85%8D%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0Upload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 赛普EAP企业适配管理平台FillData.ashx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7nsgBDZ6UVSSuyv1-19hqBQgOqd1kKpCkfUZNoF6gLhj3nKkE5E0wWcyb_rqIquQJqkYP7P8cnyHLtKJqdj8Fuv3zl4EChhJIZXoKonwAtP2clyMuqLrKBhBMqaWVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：赛普EAP企业适配管理平台
- **收录日期**：2025-12-27
- **PoC 状态**：Not yet public

## 描述

赛普 EAP 企业适配管理平台 AppData 模块的部分接口存在 SQL 注入漏洞，原因是在构建 SQL时直接拼接用户输入，未使用参数化查询或绑定变量，导致攻击者可通过 crafted 输入在未授权的情况下执行任意SQL，从而读取、篡改或删除数据库中的数据，甚至绕过部分访问控制与提升权限，影响可能涉及用户信息、配置信息、日志等敏感数据甚至造成服务中断

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10544.html
- https://ddpoc.com/DVB-2025-10482.html
- https://www.gm7.org/archives/41059
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E6%99%AE/%E8%B5%9B%E6%99%AEEAP%E4%BC%81%E4%B8%9A%E9%80%82%E9%85%8D%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0Upload%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
