---
title: 广联达Linkworks /mobileAction.ashx/do.asmx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 广联达
product: 广联达Linkworks
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gGjVcVFE3U9_rrd2xvFIk27jd20PujVib7KQ2pm7KRanh153cL2K-EYE-_sk7i7_BKp_y77UoY_rpbqeNjoH810ClbkltwsP7ePVJ1BDAF_zZf3x4Ie1n0U
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142378215
- https://cn-sec.com/archives/3182565.html
- https://www.yingjikeji.cn/sys-nd/467.html
- https://developer.aliyun.com/article/1333017
- https://bbs.decoyit.com/thread-595-1-1.html
- https://cn-sec.com/archives/tag/%E5%B9%BF%E8%81%94%E8%BE%BE
---

# 广联达Linkworks /mobileAction.ashx/do.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gGjVcVFE3U9_rrd2xvFIk27jd20PujVib7KQ2pm7KRanh153cL2K-EYE-_sk7i7_BKp_y77UoY_rpbqeNjoH810ClbkltwsP7ePVJ1BDAF_zZf3x4Ie1n0U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：广联达Linkworks
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

广联达 LinkWorks(也称为 GlinkLink 或 GTP-LinkWorks)是广联达公司(Glodon)开发的一种BIM(建筑信息模型)协同平台。广联达是中国领先的数字建造技术提供商之一，专注于为建筑、工程和建筑设计行业提供数字化解决方案。由于广联达 LinkWorks /m/mobieAction.ashx/do.asmx接口处控制器设置不当，未经身份认证的攻击者通过该漏洞写入任意文件和读取任意文件，可导致恶意代码执行、身份伪造、后门植入、敏感数据泄露，服务器被控等问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%86%99%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3do.asmx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/142378215
- https://cn-sec.com/archives/3182565.html
- https://www.yingjikeji.cn/sys-nd/467.html
- https://developer.aliyun.com/article/1333017
- https://bbs.decoyit.com/thread-595-1-1.html
- https://cn-sec.com/archives/tag/%E5%B9%BF%E8%81%94%E8%BE%BE
