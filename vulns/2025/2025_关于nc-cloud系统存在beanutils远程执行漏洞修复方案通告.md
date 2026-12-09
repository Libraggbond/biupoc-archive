---
title: 关于NC Cloud系统存在Beanutils远程执行漏洞修复方案通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NCCloud系统
published: '2025-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PuOFXLZAvnX8ps_sPiDFVtYFus9Mdtt_ZFSQu2svfWvdJj9aS_6w-mdv5vw08RTN_w2mZQFlqGUeuWVm91zmsf14NtcQlgaDkch2hlDXZ5PxRavx-UkJ4iuhNgM7L0hsacc
references:
- https://www.ufida168.com/case_detail/4140.html
- https://www.ufida168.com/support/148.html
- https://www.ufida168.com/case_detail/4141.html
---

# 关于NC Cloud系统存在Beanutils远程执行漏洞修复方案通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PuOFXLZAvnX8ps_sPiDFVtYFus9Mdtt_ZFSQu2svfWvdJj9aS_6w-mdv5vw08RTN_w2mZQFlqGUeuWVm91zmsf14NtcQlgaDkch2hlDXZ5PxRavx-UkJ4iuhNgM7L0hsacc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NCCloud系统
- **收录日期**：2025-06-19
- **PoC 状态**：Not yet public

## 描述

NCC系统存在Beanutils远程执行漏洞，恶意代码通过java.util.PriorityQueue的readObject触发反序列化，主要是通过调用了commons-beanutils库中的某个comparator的compare方法，进而调用了transform链的调用，产生反射链。利用此漏洞，黑客可直接破坏软件系统、获取服务器权限、植入木马病毒，或配合内网穿透工具间接获取数据库权限、获取客户敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4140.html
- https://www.ufida168.com/support/148.html
- https://www.ufida168.com/case_detail/4141.html
