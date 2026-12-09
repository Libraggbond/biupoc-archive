---
title: 用友 U8 Cloud 文件上传绕过漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8 Cloud
published: '2025-09-03 01:09:10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CLD-C4JGv7ee1jj4_kBj9ZCVFGLIIz9hsHgs3dfHUhtlmbf2TplGsaQqvqUZo4GPjqEy7B1TIHHhHN4Vm8TTRMgz8Q
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-U8-cloud-upload.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17793738.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%20upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137263288
- https://www.ufida168.com/support_detail/1697.html
- https://comate.baidu.com/zh/page/g2tn5f7u8qi
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%BC%A5%E5%A4%A9%E5%AE%89%E5%85%A8%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-10-26-%E3%80%90%E6%88%90%E5%8A%9F%E5%A4%8D%E7%8E%B0%E3%80%91%E7%94%A8%E5%8F%8BU8-Cloud%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 用友 U8 Cloud 文件上传绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CLD-C4JGv7ee1jj4_kBj9ZCVFGLIIz9hsHgs3dfHUhtlmbf2TplGsaQqvqUZo4GPjqEy7B1TIHHhHN4Vm8TTRMgz8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-09-03 01:09:10
- **PoC 状态**：Not yet public

## 描述

U8 cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。2025年8月29日，用友安全中心发布U8cloud所有版本存在ServiceDispatcherServlet反序列化补丁绕过实现文件上传漏洞的安全公告。经验证，本次漏洞仅针对7月28日补丁中文件上传部分逻辑进行绕过，token验证的修复逻辑未实现绕过，因此安装了7月28日补丁的用户不受此漏洞影响，建议上次未升级补丁的用户及时更新补丁进行修复。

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
