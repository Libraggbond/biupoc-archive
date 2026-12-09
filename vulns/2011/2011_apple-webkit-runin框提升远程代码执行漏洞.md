---
title: Apple Webkit Runin框提升远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple Webkit
published: '2011-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wkx7131rotFptT6i3Cw9B97SDhOU71tA6Z7jj14yUT8ke3kqi4OU1iezorMGu_wl5gq12y3YrlquoehNdveu3AgREes-jekpjrv0CnfB
references:
- https://www.zerodayinitiative.com/advisories/ZDI-10-170/
- https://support.apple.com/en-us/103588
- https://issues.chromium.org/40081903
- https://cve.imfht.com/detail/CVE-2011-0132?lang=en
- https://www.variotdbs.pl/vuln/VAR-201103-0250/
---

# Apple Webkit Runin框提升远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wkx7131rotFptT6i3Cw9B97SDhOU71tA6Z7jj14yUT8ke3kqi4OU1iezorMGu_wl5gq12y3YrlquoehNdveu3AgREes-jekpjrv0CnfB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Webkit
- **收录日期**：2011-03-04
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 Apple的iPhone Webkit库在实现上存在漏洞，远程攻击者可利用此漏洞在安装有影响系统中执行任意代码。此漏洞源于Webkit库实现CSS 2.1规范中列出的Visual Formatting Model中的Runin框需要的请求方式。在提升run-in元素时，应用程序将错误的释放其中一个run-in子元素。在尝试为此元素进行布局时，由于悬空引用应用程序将访问释放的元素。这可导致任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-10-170/
- https://support.apple.com/en-us/103588
- https://issues.chromium.org/40081903
- https://cve.imfht.com/detail/CVE-2011-0132?lang=en
- https://www.variotdbs.pl/vuln/VAR-201103-0250/
