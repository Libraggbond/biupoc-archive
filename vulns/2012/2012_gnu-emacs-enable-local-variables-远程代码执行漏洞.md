---
title: GNU Emacs “enable-local-variables” 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: GNU Emacs
published: '2012-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UgB_4ONca2WJ-LnAfeXGop9r4zlD2hfF5Z95KSrZdfZp-IjMNmRGR2B1igrJlxB86RysBs0UCo07s4M89iS1ZbrwIUoaVopKT6xrzrYnYjQqjZLgrOGQ
references:
- https://www.linuxidc.com/Linux/2012-08/68756.htm
- https://www.tenablecloud.cn/plugins/nessus/62023
- https://cxsecurity.com/issue/WLB-2012080103
- https://lwn.net/Articles/511823/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/38263
- http://download.saintcorporation.com/cgi-bin/doc.pl?document=cve_2012
- https://avd.aliyun.com/product?prod=emacs23
- https://www.openwall.com/lists/oss-security/2012/08/13/2
---

# GNU Emacs “enable-local-variables” 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UgB_4ONca2WJ-LnAfeXGop9r4zlD2hfF5Z95KSrZdfZp-IjMNmRGR2B1igrJlxB86RysBs0UCo07s4M89iS1ZbrwIUoaVopKT6xrzrYnYjQqjZLgrOGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：GNU Emacs
- **收录日期**：2012-08-25
- **PoC 状态**：Not yet public

## 描述

Emacs是一个功能强大的可扩展的实时显示文本编辑器。 GNU Emacs中存在漏洞，可被恶意攻击者利用操控用户系统。该漏洞源于评估本地文件变量时，处理‘enable-local-variables’变量存在错误。攻击者可利用该漏洞提升‘eval’表单并执行任意Lisp代码。成功的利用需要将‘enable-local-variables’设置为‘:safe’。GNU Emacs 23.2、23.3、23.4、24.1版本中存在漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.linuxidc.com/Linux/2012-08/68756.htm
- https://www.tenablecloud.cn/plugins/nessus/62023
- https://cxsecurity.com/issue/WLB-2012080103
- https://lwn.net/Articles/511823/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/38263
- http://download.saintcorporation.com/cgi-bin/doc.pl?document=cve_2012
- https://avd.aliyun.com/product?prod=emacs23
- https://www.openwall.com/lists/oss-security/2012/08/13/2
