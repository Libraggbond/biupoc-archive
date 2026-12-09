---
title: 红帆-ioffice 远程命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: 红帆
product: 红帆iOffice
published: '2021-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5GzjGkOArYL3qYusbVFigXnVvmLXv97fnRZMShcuRBjPbOFMOdEoEqn32Z05sz3aDIQ9b0bm-mjwoGgh
references:
- https://www.ddpoc.com/DVB-2021-2372.html
---

# 红帆-ioffice 远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5GzjGkOArYL3qYusbVFigXnVvmLXv97fnRZMShcuRBjPbOFMOdEoEqn32Z05sz3aDIQ9b0bm-mjwoGgh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：红帆iOffice
- **收录日期**：2021-04-01
- **PoC 状态**：Not yet public

## 描述

ioffice.net是广州红帆电脑科技有限公司基于微软.net技术在国内首家研发的信息管理平台,实现以知识管理为核心的办公自动化功能,主要为企业和政府机构提供服务。该ioffice由于没有阻止对组件'xp_cmdshell' 的 过程 'sys.xp_cmdshell' 的访问，导致远程攻击者可以直接调用xp_cmdshell进行远程命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2372.html
