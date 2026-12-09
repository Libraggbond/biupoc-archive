---
title: 用友NC /testper.jsp & /testperformance.jsp 路径存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2024-03-28 20:56:50'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NTxWWvGon6P84TSxtEmOPAR17cW32qV3KJrGe5e5v_uSEzkCJDaik5qZHQ1O2GMgM0ZiaR7hvID5LD2SFgcHjRtityYxomLQIyAtowINXGRnN9TeYFb0K9IjNtu2CReVdKWO
references:
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# 用友NC /testper.jsp & /testperformance.jsp 路径存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NTxWWvGon6P84TSxtEmOPAR17cW32qV3KJrGe5e5v_uSEzkCJDaik5qZHQ1O2GMgM0ZiaR7hvID5LD2SFgcHjRtityYxomLQIyAtowINXGRnN9TeYFb0K9IjNtu2CReVdKWO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2024-03-28 20:56:50
- **PoC 状态**：Not yet public

## 描述

用友NC系统 testper.jsp和testperformance.jsp存在远程命令执行漏洞，通过dbname参数能构建攻击语句造成远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
