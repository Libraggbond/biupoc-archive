---
title: 用友 U9 PatchFile.asmx 任意文件上传漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 用友
product: 用友U9
published: '2024-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PtI3xoWztA4bJwTfqsWVrjY0Fdd70OqsAWLxve1pQx35JQUxMKHL2l_syQlfHt9LCqyc3u53sUaSTdYkMAijbyndN90lLoXq65yfcw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B-U9-PatchFile.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BGRP-U9%E5%AD%98%E5%9C%A8PatchFile.asmx%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/qq_36334672/article/details/136449407
- https://cn-sec.com/archives/2443536.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
- https://github.com/eeeeeeeeee-code/POC
---

# 用友 U9 PatchFile.asmx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PtI3xoWztA4bJwTfqsWVrjY0Fdd70OqsAWLxve1pQx35JQUxMKHL2l_syQlfHt9LCqyc3u53sUaSTdYkMAijbyndN90lLoXq65yfcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：用友U9
- **收录日期**：2024-07-04
- **PoC 状态**：Not yet public

## 描述

用友 U9 中存在任意文件上传漏洞，此漏洞是由于未充分验证用户输入PatchFile.asmx的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B-U9-PatchFile.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BGRP-U9%E5%AD%98%E5%9C%A8PatchFile.asmx%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/qq_36334672/article/details/136449407
- https://cn-sec.com/archives/2443536.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
- https://github.com/eeeeeeeeee-code/POC
