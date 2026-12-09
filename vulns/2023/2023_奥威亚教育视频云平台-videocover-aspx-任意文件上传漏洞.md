---
title: 奥威亚教育视频云平台 VideoCover.aspx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 奥威亚教育视频云平台
published: '2023-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2neUXubhxkmGX80ekTwCAms1AlDzZeo_el93wIomBPjeVXSe4iOg1R8kISRPLEnUbfI5s-e1D36NU6xluEwf3aKCsAWw5O1AZzlOhc2QS0ujiopNrHZ1bkkfKKjh8ZxySTk
references:
- https://github.com/admin772/POC/blob/main/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0VideoCover.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3663421.html
- https://cn-sec.com/archives/2283927.html
- https://blog.csdn.net/weixin_45790890/article/details/141368617
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0/%E5%A5%A5%E5%A8%81%E4%BA%9A%E4%BA%91%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0UploadFile.aspx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3119345.html
- https://www.ddpoc.com/DVB-2023-5663.html
- https://github.com/zan8in/wy876-POC
---

# 奥威亚教育视频云平台 VideoCover.aspx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2neUXubhxkmGX80ekTwCAms1AlDzZeo_el93wIomBPjeVXSe4iOg1R8kISRPLEnUbfI5s-e1D36NU6xluEwf3aKCsAWw5O1AZzlOhc2QS0ujiopNrHZ1bkkfKKjh8ZxySTk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：奥威亚教育视频云平台
- **收录日期**：2023-12-25
- **PoC 状态**：Not yet public

## 描述

奥威亚教学视频应用云平台 VideoCover.aspx接口处存在任意文件上传漏洞，未经身份验证的攻击者可利用上传后门文件达到获取服务器权限效果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/admin772/POC/blob/main/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0VideoCover.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3663421.html
- https://cn-sec.com/archives/2283927.html
- https://blog.csdn.net/weixin_45790890/article/details/141368617
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A5%A5%E5%A8%81%E4%BA%9A%E8%A7%86%E9%A2%91%E4%BA%91%E5%B9%B3%E5%8F%B0/%E5%A5%A5%E5%A8%81%E4%BA%9A%E4%BA%91%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0UploadFile.aspx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3119345.html
- https://www.ddpoc.com/DVB-2023-5663.html
- https://github.com/zan8in/wy876-POC
