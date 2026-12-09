---
title: Mitsubishi Electric Automation MC-WorX Suite ‘IcoLaunch.dll’ ActiveX控件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Mitsubishi Electric Automation MC-WorX Suite
published: '2014-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aJ0RrFsTREDfvZCLGqkHLqBE2Q8ku5uDtzaLSh7mP1BFiLtQu20TiJzKp38xY13TOiYM-K4NrARxyU5p5-yTFI2kFZyKv5MRSesQahxAdc5acZbHdtXdgnd_nNbtpKUSQ4NbdU0_YuQqexZttGPSB_L8XJbOATEKPaxC1FS7m3EH
references:
- https://www.nsfocus.net/vulndb/24763
- https://www.tenable.com/plugins/nessus/72708
- https://nvd.nist.gov/vuln/detail/CVE-2013-2817
- https://www.isssource.com/mitsubishi-activex-control-bug/
- https://www.isssource.com/mitsubishi-fixes-activex-control/
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-2817
- https://www.tenablecloud.cn/plugins/nessus/72708
---

# Mitsubishi Electric Automation MC-WorX Suite ‘IcoLaunch.dll’ ActiveX控件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aJ0RrFsTREDfvZCLGqkHLqBE2Q8ku5uDtzaLSh7mP1BFiLtQu20TiJzKp38xY13TOiYM-K4NrARxyU5p5-yTFI2kFZyKv5MRSesQahxAdc5acZbHdtXdgnd_nNbtpKUSQ4NbdU0_YuQqexZttGPSB_L8XJbOATEKPaxC1FS7m3EH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Mitsubishi Electric Automation MC-WorX Suite
- **收录日期**：2014-02-24
- **PoC 状态**：Not yet public

## 描述

Mitsubishi Electric Automation MC-WorX Suite是日本三菱电机（Mitsubishi Electric）公司的一套基于计算机的工厂自动化软件。该软件集成了事件报警、事件管理、数据记录等组件。 Mitsubishi Electric Automation MC-WorX Suite 8.02及之前的版本中的IcoLaunch.dll文件中的ActiveX控件存在代码注入漏洞。远程攻击者可借助特制的HTML文件利用该漏洞诱使用户点击Login Client按钮，执行任意程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/24763
- https://www.tenable.com/plugins/nessus/72708
- https://nvd.nist.gov/vuln/detail/CVE-2013-2817
- https://www.isssource.com/mitsubishi-activex-control-bug/
- https://www.isssource.com/mitsubishi-fixes-activex-control/
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-2817
- https://www.tenablecloud.cn/plugins/nessus/72708
