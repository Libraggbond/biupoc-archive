---
title: 用友移动管理系统 uploadComponent 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友移动管理系统
published: '2023-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BQX3THmiO_vaJvwQgP8KQ2HFIpdG29bHK0NY7AjDsgkAI70UaorV_HV5axVpteYaLxVX3en2Tjlo-DdC8IO9irD98Lgsy2rIcnAGi41dTPpW7ZHvZlHQKtBO9H8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadIcon%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17684819.html
- https://blog.csdn.net/qq_36618918/article/details/135522438
- https://www.cnblogs.com/pursue-security/p/17764777.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-uploadApk.do-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20uploadApk.do%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/commputermac/article/details/133397426
- https://cn-sec.com/archives/2874265.html
- https://zone.ci/vulns/msec/307883.html
- https://security.zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
---

# 用友移动管理系统 uploadComponent 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BQX3THmiO_vaJvwQgP8KQ2HFIpdG29bHK0NY7AjDsgkAI70UaorV_HV5axVpteYaLxVX3en2Tjlo-DdC8IO9irD98Lgsy2rIcnAGi41dTPpW7ZHvZlHQKtBO9H8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友移动管理系统
- **收录日期**：2023-10-13
- **PoC 状态**：Not yet public

## 描述

用友移动管理系统 uploadComponent 任意文件上传漏洞，攻击者可以获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadIcon%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17684819.html
- https://blog.csdn.net/qq_36618918/article/details/135522438
- https://www.cnblogs.com/pursue-security/p/17764777.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-uploadApk.do-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20uploadApk.do%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/commputermac/article/details/133397426
- https://cn-sec.com/archives/2874265.html
- https://zone.ci/vulns/msec/307883.html
- https://security.zone.ci/e/tags/index.php?page=4&tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E&line=25&tempid=11
