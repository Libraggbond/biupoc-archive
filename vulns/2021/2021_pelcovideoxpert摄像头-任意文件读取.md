---
title: PelcoVideoXpert摄像头-任意文件读取
cve: ''
severity: 低危
type: 任意文件读取
vendor: ''
product: PelcoVideoXpert
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oDJTIIjNJFP6Fplyn3jeX1cpxUCVbV8fc7IPvU8FuJFUTs7AvVFXEtfEaX5nQuI_KLqS-53C09o32I1wW4Es76--pDlveA
references:
- https://www.ddpoc.com/DVB-2021-496.html
---

# PelcoVideoXpert摄像头-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oDJTIIjNJFP6Fplyn3jeX1cpxUCVbV8fc7IPvU8FuJFUTs7AvVFXEtfEaX5nQuI_KLqS-53C09o32I1wW4Es76--pDlveA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：PelcoVideoXpert
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Peclo 【漏洞描述】Peclo是美国知名安防摄像头制造厂商，其旗下的摄像头大量存在任意目录跳转漏洞。当攻击者输入“../”字符时，便可以跳级读取系统敏感文件，为下一步攻击做好准备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-496.html
