---
title: 中科智远科技-综合监管云平台 DownFile 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2024
vendor: ''
product: 中科智远科技综合监管云平台
published: '2024-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sf0E4XDU4JMx1br71wz5Vcs-3j__Mhg-7zjeRMJ-tMC6jzF0t-2QzlBsVn06PUdYhSF65ilzZSmva4vJsdZRA04RBK5sIYfcWdf1RrYy4RjTj44g95yu-uNVTnRRzgg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E7%A7%91%E6%99%BA%E8%BF%9C%E7%A7%91%E6%8A%80%E7%BB%BC%E5%90%88%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0/%E4%B8%AD%E7%A7%91%E6%99%BA%E8%BF%9C%E7%A7%91%E6%8A%80-%E7%BB%BC%E5%90%88%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0DownFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2954864.html
- https://www.ddpoc.com/DVB-2024-7452.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
- https://www.ddpoc.com/DVB-2024-7560.html
---

# 中科智远科技-综合监管云平台 DownFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sf0E4XDU4JMx1br71wz5Vcs-3j__Mhg-7zjeRMJ-tMC6jzF0t-2QzlBsVn06PUdYhSF65ilzZSmva4vJsdZRA04RBK5sIYfcWdf1RrYy4RjTj44g95yu-uNVTnRRzgg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2024
- **影响产品**：中科智远科技综合监管云平台
- **收录日期**：2024-08-22
- **PoC 状态**：Not yet public

## 描述

中科智远科技有限公司-综合监管云平台是一种集成了多种先进技术的信息化平台，旨在通过数据采集、分析、预警和应急处理等功能，实现对各类监管对象的全面、高效、精准管理，综合监管云平台利用“互联网+物联网”模式，结合云计算、大数据、边缘计算等先进技术，构建了一个集数据采集、统计分析、监管预警、应急安全等功能于一体的信息化监管平台。其 DownFile 接口存在未授权文件读取漏洞，未经授权的攻击者可通过该漏洞读取系统重要⽂件，导致⽹站处于不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E7%A7%91%E6%99%BA%E8%BF%9C%E7%A7%91%E6%8A%80%E7%BB%BC%E5%90%88%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0/%E4%B8%AD%E7%A7%91%E6%99%BA%E8%BF%9C%E7%A7%91%E6%8A%80-%E7%BB%BC%E5%90%88%E7%9B%91%E7%AE%A1%E4%BA%91%E5%B9%B3%E5%8F%B0DownFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2954864.html
- https://www.ddpoc.com/DVB-2024-7452.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
- https://www.ddpoc.com/DVB-2024-7560.html
