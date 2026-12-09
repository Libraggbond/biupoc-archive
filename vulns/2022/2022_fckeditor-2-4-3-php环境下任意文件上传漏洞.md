---
title: Fckeditor 2.4.3 PHP环境下任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Fckeditor
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nABj8lUQ5Uzqpn-pcGt6Det5yh8US52TTO5L8kJrBx_IQAChXb8fJ8SZX8yI_DXuEdwmWOSeFOjLWZtcOUmIQWw8w8Z-SJD2KDXuRKKTxw
references:
- https://blog.csdn.net/weixin_42582241/article/details/104439088
- https://qkl.seebug.org/vuldb/ssvid-62283
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://developer.aliyun.com/article/443590
- https://jiwo.org/ken/detail.php?id=2801
- https://misakikata.github.io/2019/05/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/mujj/articles/2019209.html
- https://blog.csdn.net/yolo5detector/article/details/152551381
- https://www.webshell.cc/260.html
- https://lcx.cc/post/3115/
- https://cloud.tencent.com/developer/article/1522652
- https://www.exploit-db.com/exploits/15484
- https://www.netspi.com/blog/technical-blog/network-pentesting/vulnerability-alert-fckeditor-arbitrary-file-upload/
- https://www.acunetix.com/vulnerabilities/web/fckeditor-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2008-6178
- https://blog.51cto.com/mrsun/204779
---

# Fckeditor 2.4.3 PHP环境下任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nABj8lUQ5Uzqpn-pcGt6Det5yh8US52TTO5L8kJrBx_IQAChXb8fJ8SZX8yI_DXuEdwmWOSeFOjLWZtcOUmIQWw8w8Z-SJD2KDXuRKKTxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Fckeditor
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

CKSource FCKeditor（现称CKEditor）是波兰CKSource公司的一套开源的、基于网页的文字编辑器。该编辑器具有轻量化、易于安装等特点。 在Fckeditor 2.3.0 - 2.4.3版本中，在upload.php文件中，检测上传的类型时，已检查却未定义拒绝后缀，导致可以上传任意后缀文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_42582241/article/details/104439088
- https://qkl.seebug.org/vuldb/ssvid-62283
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://developer.aliyun.com/article/443590
- https://jiwo.org/ken/detail.php?id=2801
- https://misakikata.github.io/2019/05/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/mujj/articles/2019209.html
- https://blog.csdn.net/yolo5detector/article/details/152551381
- https://www.webshell.cc/260.html
- https://lcx.cc/post/3115/
- https://cloud.tencent.com/developer/article/1522652
- https://www.exploit-db.com/exploits/15484
- https://www.netspi.com/blog/technical-blog/network-pentesting/vulnerability-alert-fckeditor-arbitrary-file-upload/
- https://www.acunetix.com/vulnerabilities/web/fckeditor-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2008-6178
- https://blog.51cto.com/mrsun/204779
