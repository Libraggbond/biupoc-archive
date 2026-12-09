---
title: Apple Webkit HTML元素样式远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: Apple Webkit
published: '2011-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oyECWSgw1PPxDwsA2mgB7d6xvfC_gNm8uXRp5sJ2VUG3oOEcpYmqPKMUAz5qlMhdlQ2Ftq2tabO-CN6eKI7n_YcFabSMjiw7JDh3EYiIbhg
references:
- https://support.apple.com/zh-cn/103588
- https://zhuanlan.zhihu.com/p/642806596
- https://zone.ci/aliyun/ali_nvd/217049.html
- https://support.apple.com/zh-cn/104138
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://www.tenablecloud.cn/plugins/nessus/60026
---

# Apple Webkit HTML元素样式远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oyECWSgw1PPxDwsA2mgB7d6xvfC_gNm8uXRp5sJ2VUG3oOEcpYmqPKMUAz5qlMhdlQ2Ftq2tabO-CN6eKI7n_YcFabSMjiw7JDh3EYiIbhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apple Webkit
- **收录日期**：2011-03-04
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 Apple的iPhone Webkit库在实现上存在漏洞，远程攻击者可利用此漏洞在安装有影响系统中执行任意代码。此漏洞源于应用程序解析特制HTML文件的方式，在解析定义了文档名称空间的特定元素时，该库将调用一个相同的但没有映射的悬空指针，由于没有映射，如果攻击者加载了该地址处的代码，可导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.apple.com/zh-cn/103588
- https://zhuanlan.zhihu.com/p/642806596
- https://zone.ci/aliyun/ali_nvd/217049.html
- https://support.apple.com/zh-cn/104138
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://www.tenablecloud.cn/plugins/nessus/60026
