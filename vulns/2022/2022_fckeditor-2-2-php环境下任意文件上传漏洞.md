---
title: fckeditor 2.2 PHP环境下任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: fckeditor
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DcEP7ubJ9X1PfVRG3GHpp7Acg-ZtVlOj-fGoY1OOZqU69BfXLTI7LyqfM8XTq5TQ-DIraMCtjBFRvnwYnYRlILR3eAl-VUW107BwMoM
references:
- https://qkl.seebug.org/vuldb/ssvid-88195
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://www.cnblogs.com/milantgh/p/4572346.html
- https://cloud.tencent.com/developer/article/1522652
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/FCKeditor/FCKeditor%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E9%80%9A%E6%9D%80/
- https://docs.google.com/document/d/1w_61xR8U7nmn4Y0CvBHpG1uFIU2ORx69QnqTxQt8Km0/edit?pli=1
- https://blog.csdn.net/HackCode/article/details/2727129
- https://www.cnetsec.com/article/12787.html
- https://bbs.chaitin.cn/topic/3072
- https://lcx.cc/post/3115/
- https://www.exploit-db.com/exploits/13835
- https://nvd.nist.gov/vuln/detail/CVE-2008-6178
- https://www.exploit-db.com/exploits/1484
- https://www.exploit-db.com/exploits/15484
- https://qkl.seebug.org/vuldb/ssvid-4808
---

# fckeditor 2.2 PHP环境下任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DcEP7ubJ9X1PfVRG3GHpp7Acg-ZtVlOj-fGoY1OOZqU69BfXLTI7LyqfM8XTq5TQ-DIraMCtjBFRvnwYnYRlILR3eAl-VUW107BwMoM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：fckeditor
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

CKSource FCKeditor（现称CKEditor）是波兰CKSource公司的一套开源的、基于网页的文字编辑器。该编辑器具有轻量化、易于安装等特点。 在Fckeditor 2.x <=2.2版本中，在upload.php文件中，检测上传的类型时，没有完全检查Media类型，导致可以上传任意后缀文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-88195
- https://github.com/ReAbout/web-sec/blob/master/exp/EXP-FCK.md
- https://www.cnblogs.com/milantgh/p/4572346.html
- https://cloud.tencent.com/developer/article/1522652
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/FCKeditor/FCKeditor%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E%E9%80%9A%E6%9D%80/
- https://docs.google.com/document/d/1w_61xR8U7nmn4Y0CvBHpG1uFIU2ORx69QnqTxQt8Km0/edit?pli=1
- https://blog.csdn.net/HackCode/article/details/2727129
- https://www.cnetsec.com/article/12787.html
- https://bbs.chaitin.cn/topic/3072
- https://lcx.cc/post/3115/
- https://www.exploit-db.com/exploits/13835
- https://nvd.nist.gov/vuln/detail/CVE-2008-6178
- https://www.exploit-db.com/exploits/1484
- https://www.exploit-db.com/exploits/15484
- https://qkl.seebug.org/vuldb/ssvid-4808
