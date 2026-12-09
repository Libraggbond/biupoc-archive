---
title: Apache Axis2 Version 'xsd'参数-目录遍历
cve: ''
severity: 中危
type: 目录遍历
vendor: apache
product: Axis2
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7gomBOXZ6lny2c81BVPno-WChecADcOgyGxmhsScj_oXvkpq_vsYrUPtdvIoSeft-CDGTOJcYRD8s38GrKhDsC9gdw7y3Q
references:
- https://www.ddpoc.com/DVB-2021-78.html
---

# Apache Axis2 Version 'xsd'参数-目录遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7gomBOXZ6lny2c81BVPno-WChecADcOgyGxmhsScj_oXvkpq_vsYrUPtdvIoSeft-CDGTOJcYRD8s38GrKhDsC9gdw7y3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：Axis2
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apache Axis2 【漏洞描述】 ApacheAxis2包含的'version'脚本不正确过滤用户提交给"xsd"参数的数据，攻击者可以通过目录遍历攻击，查看系统文件内容，如配置文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-78.html
