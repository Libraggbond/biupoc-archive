---
title: 泛微E-Cology ReceiveCCRequestByXml 存在XXE漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 泛微
product: 泛微ECology
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jZC0pNQQyafM14A8hbqcfOA7iykM6x3hr7lzn_lsk4ZQrCDZRT3z2wR8i-0AMeMZh3IGBS0SYCvPk-vq1SDWO5c7p0zk_Zy5ReYB2LZrHw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReceiveCCRequestByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://cn-sec.com/archives/1899864.html
- https://www.cnblogs.com/uein/p/17604841.html
- https://bbs.chaitin.cn/topic/638
- https://jx-yanxin.com/h-nd-10.html
- https://bbs.decoyit.com/thread-773-1-1.html
- https://avd.aliyun.com/detail?id=AVD-2023-1658131
---

# 泛微E-Cology ReceiveCCRequestByXml 存在XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jZC0pNQQyafM14A8hbqcfOA7iykM6x3hr7lzn_lsk4ZQrCDZRT3z2wR8i-0AMeMZh3IGBS0SYCvPk-vq1SDWO5c7p0zk_Zy5ReYB2LZrHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：泛微ECology
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

泛微e-cology某处功能点最初针对用户输入的过滤不太完善，导致在处理用户输入时可触发XXE。后续修复规则依旧可被绕过，本次漏洞即为之前修复规则的绕过。攻击者可利用该漏洞列目录、读取文件，甚至可能获取应用系统的管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReceiveCCRequestByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://cn-sec.com/archives/1899864.html
- https://www.cnblogs.com/uein/p/17604841.html
- https://bbs.chaitin.cn/topic/638
- https://jx-yanxin.com/h-nd-10.html
- https://bbs.decoyit.com/thread-773-1-1.html
- https://avd.aliyun.com/detail?id=AVD-2023-1658131
