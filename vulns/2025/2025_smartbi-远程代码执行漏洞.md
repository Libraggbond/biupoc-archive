---
title: Smartbi 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: smartbi
product: Smartbi
published: '2025-08-18 15:33:14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T2sRSk7Qrw0RCCwPNN7PDPm6-ROBQDdfrjojmejBfDCtZiSV8yxV4K3XOD6lKLbMMrD_owlTx5RkipA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Smartbi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Zephyr07/articles/19056342
- https://da22le.github.io/smartbi-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
- https://www.secrss.com/articles/52381
- https://stack.chaitin.com/techblog/detail/122
- https://nox.qianxin.com/vulnerability/detail/QVD-2023-5326
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://cert.360.cn/warning/detail?id=6405b13b7bb31e9ce600afae
- https://cn-sec.com/archives/2009196.html
---

# Smartbi 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T2sRSk7Qrw0RCCwPNN7PDPm6-ROBQDdfrjojmejBfDCtZiSV8yxV4K3XOD6lKLbMMrD_owlTx5RkipA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Smartbi
- **收录日期**：2025-08-18 15:33:14
- **PoC 状态**：Not yet public

## 描述

SmartBi 是一款专业的企业级商业智能（BI）平台，致力于为用户提供高效、灵活的数据分析与可视化解决方案。它支持多源数据整合、自助式分析以及智能报表生成，帮助团队快速洞察业务趋势，赋能数据驱动的决策。Smartbi官方发布安全补丁修复了一处远程代码执行漏洞，该漏洞导致攻击者可绕过认证并调用后台接口实现远程代码执行。利用难度较低，建议受影响的用户尽快修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Smartbi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Zephyr07/articles/19056342
- https://da22le.github.io/smartbi-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
- https://www.secrss.com/articles/52381
- https://stack.chaitin.com/techblog/detail/122
- https://nox.qianxin.com/vulnerability/detail/QVD-2023-5326
- https://qkl.seebug.org/vuldb/ssvid-99716
- https://cert.360.cn/warning/detail?id=6405b13b7bb31e9ce600afae
- https://cn-sec.com/archives/2009196.html
