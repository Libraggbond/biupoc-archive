---
title: 亿赛通电子文档安全管理系统 /DownLoadMail 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,两高一弱
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q0RpDnCtKdS_xNO8wGKIajcSjkAvbypotjtyH1ObU9RfGtXb2XBvEqGGFuZtL15Dp7Qi9SrQepPRnAd_uRwbsHka-x025kx1kwfMFYyC-9jW8mkAItPSZxTUqFtK-c_1r9ad
references:
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/CRlife/YisaiExploitGUI
- https://github.com/zeroChen00/exp-poc
- https://github.com/DMW11525708/wiki
- https://get-shell.com/3601.html
- https://stack.chaitin.com/vuldb/detail/be7c857f-fe33-4752-abd7
- https://caidaome.com/?post=717
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://cn-sec.com/archives/2511666.html
---

# 亿赛通电子文档安全管理系统 /DownLoadMail 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q0RpDnCtKdS_xNO8wGKIajcSjkAvbypotjtyH1ObU9RfGtXb2XBvEqGGFuZtL15Dp7Qi9SrQepPRnAd_uRwbsHka-x025kx1kwfMFYyC-9jW8mkAItPSZxTUqFtK-c_1r9ad) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,两高一弱
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统(简称:CDG)是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，系统具有透明加密、主动加密、智能加密等多种加密方式，用户可根据部门涉密程度的不同(如核心部门和普通部门)，部署力度轻重不一的梯度式文档加密防护，实现技术、管理、审计进行有机的结合，在内部构建起立体化的整体信息防泄露体系，使得成本、效率和安全三者达到平衡，实现电子文档的数据安全。亿赛通电子文档安全管理系统DownLoadMail接口处任意文件读取漏洞，未经身份验证的攻击者利用此漏洞获取系统内部敏感文件信息，导致系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC
- https://github.com/CRlife/YisaiExploitGUI
- https://github.com/zeroChen00/exp-poc
- https://github.com/DMW11525708/wiki
- https://get-shell.com/3601.html
- https://stack.chaitin.com/vuldb/detail/be7c857f-fe33-4752-abd7
- https://caidaome.com/?post=717
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://cn-sec.com/archives/2511666.html
