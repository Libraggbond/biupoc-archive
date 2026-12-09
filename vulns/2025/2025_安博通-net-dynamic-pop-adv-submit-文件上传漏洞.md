---
title: 安博通 net_dynamic_pop_adv_submit 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2023
vendor: ''
product: 安博通
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YSOGDLJbmlQ3p8ezR1_5BUmgEyyKK5_o-5IjGz8K4HH4Ty704YbVXqJE2UtnYZBiptPnomtz9QD2WuAmLVxIOpAK2G-d7ZZG3woQfJsQvL2O8w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E6%81%92/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3net_dynamic_pop_adv_submit%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148151711
- https://wiki.shikangsi.com/post/5728/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://blog.csdn.net/m0_46317063/article/details/132354370
---

# 安博通 net_dynamic_pop_adv_submit 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YSOGDLJbmlQ3p8ezR1_5BUmgEyyKK5_o-5IjGz8K4HH4Ty704YbVXqJE2UtnYZBiptPnomtz9QD2WuAmLVxIOpAK2G-d7ZZG3woQfJsQvL2O8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2023
- **影响产品**：安博通
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

安博通的部分网络设备是一系列为网络管理和安全而设计的硬件产品，被 H3C、迈普、安恒、锐捷等厂商 OEM。这些设备旨在提供高效的上网行为管理、防火墙服务以及其他网络安全功能。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E6%81%92/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3net_dynamic_pop_adv_submit%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148151711
- https://wiki.shikangsi.com/post/5728/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://blog.csdn.net/m0_46317063/article/details/132354370
