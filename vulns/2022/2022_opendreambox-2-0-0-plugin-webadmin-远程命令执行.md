---
title: OpenDreamBox 2.0.0 - Plugin WebAdmin 远程命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: OpenDreamBox
published: '2022-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JCJNGdvWkJJ2tT-Xf9qqdbdy9aZvI-Wpor22MJTsv-IJdsmutgCvGuAo18WV-8d14hlnoWSBb2i3IIoPzzaLlBlwKWsPUVRTZVja4q0N4w
references:
- https://www.ddpoc.com/DVB-2022-3249.html
---

# OpenDreamBox 2.0.0 - Plugin WebAdmin 远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JCJNGdvWkJJ2tT-Xf9qqdbdy9aZvI-Wpor22MJTsv-IJdsmutgCvGuAo18WV-8d14hlnoWSBb2i3IIoPzzaLlBlwKWsPUVRTZVja4q0N4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：OpenDreamBox
- **收录日期**：2022-01-17
- **PoC 状态**：Not yet public

## 描述

opendreambox是一套嵌入式Linux系统的构建框架。webadmin plugin是其中的一个Web管理插件。opendreambox2.0.0版本中的webadmin插件的enigma2-plugins/blob/master/webadmin/src/WebChilds/Script.py文件存在操作系统命令注入漏洞。远程攻击者可通过向/scriptURL发送带有shell元字符的‘command’参数利用该漏洞执行任意的操作系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3249.html
