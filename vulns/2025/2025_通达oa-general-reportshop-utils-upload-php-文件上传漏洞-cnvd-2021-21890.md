---
title: 通达OA /general/reportshop/utils/upload.php 文件上传漏洞（CNVD-2021-21890）
cve: ''
severity: 严重
type: 文件上传,两高一弱2025
vendor: 通达
product: 通达OA
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_0r2bV-vtfNg6AceBW6jf0QeM0oeCL7sXqMiW1FKc7OzlFhetKNeiVnN5w_sMUnR_7IiPJ9xYM3BEUMvjANuHZy8_QkbFVs4cjnoYUeE2axpCScWCj9LjHx-5NcmBBxl3bJG7k9umIg45LtGa7HmSA
references:
- https://github.com/YinWC/2021hvv_vul/blob/master/0415/%E9%80%9A%E8%BE%BEOA%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20-%20CNVD-2021-21890.md
- https://stack.chaitin.com/poc/detail/4735
- https://www.wanganke.com/web/article/show/11
- https://zone.ci/e/tags/index.php?page=40&tagname=%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- https://gitee.com/kiang70/HW20210421Vul
---

# 通达OA /general/reportshop/utils/upload.php 文件上传漏洞（CNVD-2021-21890）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_0r2bV-vtfNg6AceBW6jf0QeM0oeCL7sXqMiW1FKc7OzlFhetKNeiVnN5w_sMUnR_7IiPJ9xYM3BEUMvjANuHZy8_QkbFVs4cjnoYUeE2axpCScWCj9LjHx-5NcmBBxl3bJG7k9umIg45LtGa7HmSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,两高一弱2025
- **影响产品**：通达OA
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

通达OA是一款专业的协同办公自动化软件，为企业提供全面的办公管理解决方案。通达OA /general/reportshop/utils/upload.php 接口存在目录穿越文件上传漏洞，攻击者可以通过构造上传目录，配合 /ispirit/interface/gateway.php 接口的文件包含漏洞，上传并解析任意 PHP 代码，取得服务器控制权，获取敏感信息，篡改数据或破坏网站可用性，可能导致企业核心数据泄露或业务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/YinWC/2021hvv_vul/blob/master/0415/%E9%80%9A%E8%BE%BEOA%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20-%20CNVD-2021-21890.md
- https://stack.chaitin.com/poc/detail/4735
- https://www.wanganke.com/web/article/show/11
- https://zone.ci/e/tags/index.php?page=40&tagname=%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- https://gitee.com/kiang70/HW20210421Vul
