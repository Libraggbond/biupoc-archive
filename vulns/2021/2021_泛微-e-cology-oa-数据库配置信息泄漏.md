---
title: 泛微 E-cology OA 数据库配置信息泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: 泛微
product: 泛微E-cologyOA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mBwSobnqUauFPCgXcSyASvWo_bY_FEAckCt16A_oEdRkzsdQk92vzKOHnv70-H8wSKslkfqre39NYfusrcTJ_3poN6kutaVPXA
references:
- https://www.ddpoc.com/DVB-2021-2221.html
---

# 泛微 E-cology OA 数据库配置信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mBwSobnqUauFPCgXcSyASvWo_bY_FEAckCt16A_oEdRkzsdQk92vzKOHnv70-H8wSKslkfqre39NYfusrcTJ_3poN6kutaVPXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：泛微E-cologyOA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】泛微OA 【涉及版本】包括但不限于泛微 E-cology OA 8.0、9.0 版本【漏洞描述】泛微产品技术研发专注于协同管理软件领域，拥有自主知识产权的协同管理软件系列产品，并致力于以协同 OA 为核心帮助企业构建全员统一的移动办公平台。泛微OA 系统的 /mobile/DBconfigReader.jsp 文件中会将当前连接数据库的用户名密码，url，logintype 等信息进行 des加密，并最终进行返回，对返回信息可以直接通过 des 解密获取明文信息。攻击者可通过该漏洞页面直接获取到数据库配置信息，泛微e-cology默认数据库大多为MSSQL数据库，如果攻击者可直接访问数据库,则可直接获取用户数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2221.html
