---
title: 青铜器RDM研发管理平台 upload接口 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 青铜器RDM研发管理平台
published: '2024-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fK9eFGaZKCfOq0cPTNCdjquKneAbh1AqW5CO-_r1Q3g4yd09yfrbeKnVLgvkgJ4A5Xvf7l-bbE4v8uFAJagdT3vWI-0KR7Ov_J4MterNhOnEGtQGTndN2bl66P9ZQwE
references:
- https://cn-sec.com/archives/3846729.html
- https://github.com/eeeeeeeeee-code/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0193295
- https://deded.de/archives/969c8613-5788-4b5f-b573-9c3fa51e5b27
- https://github.com/k3ppf0r/2024-PocLib
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/12
---

# 青铜器RDM研发管理平台 upload接口 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fK9eFGaZKCfOq0cPTNCdjquKneAbh1AqW5CO-_r1Q3g4yd09yfrbeKnVLgvkgJ4A5Xvf7l-bbE4v8uFAJagdT3vWI-0KR7Ov_J4MterNhOnEGtQGTndN2bl66P9ZQwE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：青铜器RDM研发管理平台
- **收录日期**：2024-09-04
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3846729.html
- https://github.com/eeeeeeeeee-code/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0193295
- https://deded.de/archives/969c8613-5788-4b5f-b573-9c3fa51e5b27
- https://github.com/k3ppf0r/2024-PocLib
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/12
