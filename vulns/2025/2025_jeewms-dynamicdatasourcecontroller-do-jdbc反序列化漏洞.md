---
title: JEEWMS dynamicDataSourceController.do JDBC反序列化漏洞
cve: ''
severity: 中危
type: 反序列化漏洞
vendor: jeewms
product: JeeWMS
published: '2025-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8reAypxBO43j0rmqJgZjlWzJqDge5jPL2sww8zKULr5ezW8FRG2HHKiwB0syCi98lTGKPFgevGHU1UCPvR1yJGTWvcYYziT5_TV6PdRlJyxmwZA-Aw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FdynamicDataSourceController.do%E5%AD%98%E5%9C%A8JDBC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8798.html
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/jeewms%20%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/category_11589022.html
- https://fushuling.com/index.php/2026/03/17/xctf-suctf2026-jdbc-masterwms/
- https://github.com/iemotion/POC
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# JEEWMS dynamicDataSourceController.do JDBC反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8reAypxBO43j0rmqJgZjlWzJqDge5jPL2sww8zKULr5ezW8FRG2HHKiwB0syCi98lTGKPFgevGHU1UCPvR1yJGTWvcYYziT5_TV6PdRlJyxmwZA-Aw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：反序列化漏洞
- **影响产品**：JeeWMS
- **收录日期**：2025-02-18
- **PoC 状态**：Not yet public

## 描述

JeeWMS是一款免费开源的仓库管理系统，支持3PL和厂内物流，涵盖订单管理，仓储管理，计费管理，现场作业，RFID，AGV等功能。本文介绍了系统的简介，功能，安装，截图和链接，适合仓储企业和开发者参考。厦门市灵鹿谷科技有限公司JEEWMSdynamicDataSourceController.do JDBC反序列化漏洞，导致攻击者可以获取系统主机权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FdynamicDataSourceController.do%E5%AD%98%E5%9C%A8JDBC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8798.html
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/jeewms%20%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/category_11589022.html
- https://fushuling.com/index.php/2026/03/17/xctf-suctf2026-jdbc-masterwms/
- https://github.com/iemotion/POC
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
