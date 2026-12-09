---
title: 易宝 OA /SmartTradeScan/StockTake/SetScanQty txtBoxNo SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 易宝
product: 易宝OA
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CP3W6fgbrNTAwbV3XlrkLoc82KIFUJHN5Uxatk7IXFNDDY3YsWsvgv9OEvx-1I8t8IJa7Hm8A5VX9F1MQU3rN0nCPpjgWmxMLbTElQQE4HvpuB-k-FRa181qpo1hDXfr
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-ExecuteSqlForDataSet%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6630.html
- https://zone.ci/vulns/msec/307867.html
- https://cn-sec.com/archives/2640670.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-BasicService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2686486.html
- https://zone.ci/vulns/msec/307868.html
---

# 易宝 OA /SmartTradeScan/StockTake/SetScanQty txtBoxNo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CP3W6fgbrNTAwbV3XlrkLoc82KIFUJHN5Uxatk7IXFNDDY3YsWsvgv9OEvx-1I8t8IJa7Hm8A5VX9F1MQU3rN0nCPpjgWmxMLbTElQQE4HvpuB-k-FRa181qpo1hDXfr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

SmartTradeScan是一款用于库存盘点的软件系统。其StockTake模块下的SetScanQty接口存在SQL注入漏洞，攻击者可通过精心构造的txtBoxNo参数向数据库注入恶意SQL代码。由于该接口未对用户输入进行充分的过滤和转义，攻击者能够利用此漏洞执行任意SQL命令，从而可能窃取、篡改或删除数据库中的敏感库存信息，对企业的供应链管理造成严重影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-ExecuteSqlForDataSet%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6630.html
- https://zone.ci/vulns/msec/307867.html
- https://cn-sec.com/archives/2640670.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-BasicService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2686486.html
- https://zone.ci/vulns/msec/307868.html
