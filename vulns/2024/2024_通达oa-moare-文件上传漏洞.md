---
title: 通达OA /moare 文件上传漏洞
cve: ''
severity: 高危
type: 两高一弱,文件上传
vendor: 通达
product: 通达OA
published: '2024-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hLasAlZ9xH_2xO5TQW5UUooQ6UTZzmNccOeIY9iYFuK8rrLv9EsAgn1-X4rxxzcWv2UkgngIde09zBDhWA
references:
- https://blog.csdn.net/m0_46381222/article/details/143140162
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.2-upload.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/201174
- https://joner11234.github.io/article/bdd0a488.html
- https://www.cnblogs.com/L0ading/p/12565426.html
- https://forum.90sec.com/t/topic/915
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.2%20upload.php%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://developer.aliyun.com/article/1214328
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-05149
- https://zhuanlan.zhihu.com/p/234519823
- https://cloud.tencent.cn/developer/article/1921368
- https://rivers.chaitin.cn/blog/cq94j390lnechd243gcg
- https://lanvnal.com/2020/03/31/tong-da-oa-ren-yi-wen-jian-shang-chuan-wen-jian-bao-han/
- https://qiita.com/shimizukawasaki/items/8f801193b9ffc6e04d2d
- https://zhuanlan.zhihu.com/p/139523905
- https://cn-sec.com/archives/3173253.html
---

# 通达OA /moare 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hLasAlZ9xH_2xO5TQW5UUooQ6UTZzmNccOeIY9iYFuK8rrLv9EsAgn1-X4rxxzcWv2UkgngIde09zBDhWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：两高一弱,文件上传
- **影响产品**：通达OA
- **收录日期**：2024-09-27
- **PoC 状态**：Not yet public

## 描述

通达OA（Office Anywhere网络智能办公系统）是由北京通达信科科技有限公司自主研发的协同办公自动化软件。通达OA /moare 接口存在文件上传漏洞，攻击者可以利用漏洞上传webshell，从而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/m0_46381222/article/details/143140162
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%80%9A%E8%BE%BEOA-v11.2-upload.php-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/201174
- https://joner11234.github.io/article/bdd0a488.html
- https://www.cnblogs.com/L0ading/p/12565426.html
- https://forum.90sec.com/t/topic/915
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.2%20upload.php%20%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://developer.aliyun.com/article/1214328
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-05149
- https://zhuanlan.zhihu.com/p/234519823
- https://cloud.tencent.cn/developer/article/1921368
- https://rivers.chaitin.cn/blog/cq94j390lnechd243gcg
- https://lanvnal.com/2020/03/31/tong-da-oa-ren-yi-wen-jian-shang-chuan-wen-jian-bao-han/
- https://qiita.com/shimizukawasaki/items/8f801193b9ffc6e04d2d
- https://zhuanlan.zhihu.com/p/139523905
- https://cn-sec.com/archives/3173253.html
