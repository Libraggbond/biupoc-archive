---
title: 用友u8 cloud 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8+
published: '2022-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UhK1PIkKujv_Ub8gS5S8XaSKZYks-JxASVTmNMLX75qhSU-IFbdlNc6r2acN5cCxXmFjb2Rj392NlnOy
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-U8-cloud-upload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17793738.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%20upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://www.ufida168.com/support_detail/1697.html
- https://comate.baidu.com/zh/page/g2tn5f7u8qi
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%BC%A5%E5%A4%A9%E5%AE%89%E5%85%A8%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-10-26-%E3%80%90%E6%88%90%E5%8A%9F%E5%A4%8D%E7%8E%B0%E3%80%91%E7%94%A8%E5%8F%8BU8-Cloud%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386207.html
- https://www.cnblogs.com/pursue-security/p/17685037.html
- https://medium.com/@tvvzvpb186/yonyou-u8-cloud-rce-file-upload-bypass-confirmed-f5b6d26c426f
- https://nvd.nist.gov/vuln/detail/CVE-2025-12344
---

# 用友u8 cloud 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UhK1PIkKujv_Ub8gS5S8XaSKZYks-JxASVTmNMLX75qhSU-IFbdlNc6r2acN5cCxXmFjb2Rj392NlnOy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8+
- **收录日期**：2022-09-27
- **PoC 状态**：Not yet public

## 描述

用友u8 cloud存在文件上传漏洞，攻击者可以利用这个漏洞上传恶意文件内容并进一步控制服务器

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-U8-cloud-upload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17793738.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%20upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://www.ufida168.com/support_detail/1697.html
- https://comate.baidu.com/zh/page/g2tn5f7u8qi
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%BC%A5%E5%A4%A9%E5%AE%89%E5%85%A8%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-10-26-%E3%80%90%E6%88%90%E5%8A%9F%E5%A4%8D%E7%8E%B0%E3%80%91%E7%94%A8%E5%8F%8BU8-Cloud%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386207.html
- https://www.cnblogs.com/pursue-security/p/17685037.html
- https://medium.com/@tvvzvpb186/yonyou-u8-cloud-rce-file-upload-bypass-confirmed-f5b6d26c426f
- https://nvd.nist.gov/vuln/detail/CVE-2025-12344
