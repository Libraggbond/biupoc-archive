---
title: 蓝凌OA sysUiExtend.do 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: landray
product: 蓝凌EKP
published: '2025-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FNUqKol5kr5ffipQmnCUH28SXvQMZ1jeB9e0hXH8iPEv4XC4d_tOLKsPISwadR_-c58i1oBKwqDbR0QNCKSmeOOeEFernj3-fm7mQMf1dHxv
references:
- https://www.cnblogs.com/spmonkey/p/17858153.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E8%93%9D%E5%87%8C-OA-RCE.md
- https://blog.csdn.net/qq_33906495/article/details/135220684
- https://stack.chaitin.com/tool/detail/1256
- https://github.com/Only-MrLi/POC/blob/main/%E8%93%9D%E5%87%8COAsysUiComponent_%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/cwkiller/p/18957050
- https://cn-sec.com/archives/2290348.html
- https://cn-sec.com/archives/2425701.html
- https://zone.ci/e/search/result/?searchid=19
- https://bbs.decoyit.com/thread-588-1-1.html
---

# 蓝凌OA sysUiExtend.do 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FNUqKol5kr5ffipQmnCUH28SXvQMZ1jeB9e0hXH8iPEv4XC4d_tOLKsPISwadR_-c58i1oBKwqDbR0QNCKSmeOOeEFernj3-fm7mQMf1dHxv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：蓝凌EKP
- **收录日期**：2025-09-11
- **PoC 状态**：Not yet public

## 描述

蓝凌OA sysUiExtend.do 存在任意文件上传漏洞，攻击者可以利用该漏洞上传恶意文件执行任意命令，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/17858153.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E8%93%9D%E5%87%8C-OA-RCE.md
- https://blog.csdn.net/qq_33906495/article/details/135220684
- https://stack.chaitin.com/tool/detail/1256
- https://github.com/Only-MrLi/POC/blob/main/%E8%93%9D%E5%87%8COAsysUiComponent_%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/cwkiller/p/18957050
- https://cn-sec.com/archives/2290348.html
- https://cn-sec.com/archives/2425701.html
- https://zone.ci/e/search/result/?searchid=19
- https://bbs.decoyit.com/thread-588-1-1.html
